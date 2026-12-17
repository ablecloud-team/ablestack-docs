import java.io.InputStream;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.*;
import java.nio.file.*;
import java.security.KeyStore;
import java.security.cert.CertificateFactory;
import java.time.*;
import java.time.temporal.ChronoUnit;
import java.util.*;
import java.util.stream.Collectors;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import javax.net.ssl.*;
import static java.nio.charset.StandardCharsets.UTF_8;

public class Mold {
    static String env(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) throw new IllegalArgumentException(name);
        return value;
    }

    static String encode(String value) {
        return URLEncoder.encode(value, UTF_8).replace("+", "%20");
    }

    static SSLContext trust(String file) throws Exception {
        if (file == null || file.isBlank()) return SSLContext.getDefault();
        var store = KeyStore.getInstance(KeyStore.getDefaultType());
        store.load(null, null);
        try (InputStream in = Files.newInputStream(Path.of(file))) {
            var chain = CertificateFactory.getInstance("X.509").generateCertificates(in);
            for (var cert : chain) store.setCertificateEntry("ca-" + store.size(), cert);
        }
        var tm = TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm());
        tm.init(store);
        var ssl = SSLContext.getInstance("TLS");
        ssl.init(null, tm.getTrustManagers(), null);
        return ssl;
    }

    public static void main(String[] args) throws Exception {
        var uri = URI.create(env("MOLD_ENDPOINT"));
        if (!"https".equals(uri.getScheme()) || uri.getHost() == null ||
            uri.getUserInfo() != null || uri.getQuery() != null || uri.getFragment() != null)
            throw new IllegalArgumentException("HTTPS 주소를 확인하세요.");
        var params = new TreeMap<String,String>();
        params.put("command", "listVirtualMachines");
        params.put("id", UUID.fromString(env("MOLD_VM_ID")).toString());
        params.put("response", "json");
        params.put("apikey", env("MOLD_KEY"));
        params.put("signatureversion", "3");
        params.put("expires", Instant.now().plusSeconds(300).truncatedTo(ChronoUnit.SECONDS).toString());
        var body = params.entrySet().stream()
            .map(e -> e.getKey() + "=" + encode(e.getValue()))
            .collect(Collectors.joining("&"));
        var mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(env("MOLD_SECRET").getBytes(UTF_8), "HmacSHA256"));
        var signature = mac.doFinal(body.toLowerCase(Locale.ROOT).getBytes(UTF_8));
        body += "&signature=" + encode(Base64.getEncoder().encodeToString(signature));
        var client = HttpClient.newBuilder().connectTimeout(Duration.ofSeconds(10))
            .sslContext(trust(System.getenv("MOLD_VERIFY"))).build();
        var request = HttpRequest.newBuilder(uri).timeout(Duration.ofSeconds(30))
            .header("Content-Type", "application/x-www-form-urlencoded")
            .POST(HttpRequest.BodyPublishers.ofString(body)).build();
        var response = client.send(request, HttpResponse.BodyHandlers.ofString(UTF_8));
        if (response.statusCode() != 200)
            throw new IllegalStateException("Mold HTTP " + response.statusCode());
        System.out.println(response.body());
    }
}
