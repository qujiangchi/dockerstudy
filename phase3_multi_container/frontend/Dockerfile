# 使用更轻量级的Nginx镜像
FROM nginx:alpine

# 复制HTML文件和配置
COPY index.html /usr/share/nginx/html/
COPY nginx.conf /etc/nginx/conf.d/default.conf

# 暴露端口
EXPOSE 80

# 启动Nginx
CMD ["nginx", "-g", "daemon off;"]
