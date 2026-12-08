FROM nginx:1.30-alpine

COPY docker/nginx/default.conf /etc/nginx/conf.d/default.conf
COPY docusaurus/build/ /usr/share/nginx/html/

EXPOSE 80
