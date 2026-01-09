# 使用官方Nginx镜像作为基础镜像
FROM nginx:latest

# 维护者信息（可选）
LABEL maintainer="dockerstudy@example.com"

# 将自定义HTML页面复制到Nginx的默认文档根目录
COPY index.html /usr/share/nginx/html/

# 暴露80端口
EXPOSE 80

# 启动Nginx服务（默认命令，可省略）
CMD ["nginx", "-g", "daemon off;"]