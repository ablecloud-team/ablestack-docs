# Bash에서 source ./connect.sh 로 실행합니다.
read -r -p 'Mold HTTPS API 주소 (/client/api 포함) > ' MOLD_ENDPOINT
read -r -p '사내 CA 인증서의 절대 경로 (공인 인증서이면 Enter) > ' MOLD_VERIFY
read -r -s -p 'API Key > ' MOLD_KEY
printf '\n'
read -r -s -p 'Secret Key > ' MOLD_SECRET
printf '\n'
if [[ $MOLD_ENDPOINT != https://*/client/api || -z $MOLD_KEY || -z $MOLD_SECRET ]]; then
  echo 'HTTPS 주소와 키 쌍을 확인하세요.' >&2
  unset MOLD_KEY MOLD_SECRET
  return 1
fi
if [[ -n $MOLD_VERIFY && ( $MOLD_VERIFY != /* || ! -r $MOLD_VERIFY ) ]]; then
  echo '읽을 수 있는 CA 파일의 절대 경로를 입력하세요.' >&2
  unset MOLD_KEY MOLD_SECRET
  return 1
fi
export MOLD_ENDPOINT MOLD_KEY MOLD_SECRET MOLD_VALIDATE_CERTS=true
unset CMK_PROFILE CMK_DEBUG TF_LOG CLOUDSTACK_DANGEROUS_NO_TLS_VERIFY
export CMK_URL="$MOLD_ENDPOINT" CMK_API_KEY="$MOLD_KEY" CMK_SECRET_KEY="$MOLD_SECRET"
export CLOUDSTACK_API_URL="$MOLD_ENDPOINT" CLOUDSTACK_API_KEY="$MOLD_KEY"
export CLOUDSTACK_SECRET_KEY="$MOLD_SECRET"
if [[ -n $MOLD_VERIFY ]]; then
  export MOLD_VERIFY SSL_CERT_FILE="$MOLD_VERIFY" CLOUDSTACK_CA_CERT_FILE="$MOLD_VERIFY"
else
  unset MOLD_VERIFY SSL_CERT_FILE CLOUDSTACK_CA_CERT_FILE
fi
