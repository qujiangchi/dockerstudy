# Docker实践项目

这是一个Docker学习实践项目，涵盖了Docker从基础到进阶的完整学习路径。

## 项目结构

```
dockerstudy/
├── phase1_basics/          # Docker基础练习
│   ├── commands/           # 基础命令练习
│   └── dockerfile_basic/   # Dockerfile基础练习
├── phase2_advanced/        # Docker进阶练习
│   ├── data_management/    # 数据持久化练习
│   └── networking/         # 网络配置练习
└── phase3_multi_container/  # 多容器应用部署
    ├── frontend/           # Nginx前端服务
    ├── backend/            # Flask后端服务
    └── docker-compose.yml  # 服务编排配置
```

## 学习内容

1. **Docker基础命令练习**
2. **自定义镜像构建（Dockerfile）**
3. **容器网络配置**
4. **数据持久化**
5. **Flask + MySQL应用构建**
6. **Docker Compose编排**
7. **镜像优化**
8. **容器监控与日志管理**

## 技术栈

- 前端：Nginx
- 后端：Python Flask
- 数据库：MySQL 5.7
- 容器编排：Docker Compose

## 使用说明

### 基础练习

1. **命令练习**：查看 `phase1_basics/commands/` 目录下的命令示例
2. **Dockerfile练习**：查看 `phase1_basics/dockerfile_basic/` 目录下的Dockerfile

### 多容器应用部署

```bash
# 进入多容器应用目录
cd phase3_multi_container

# 构建并启动服务
docker-compose up -d --build

# 查看服务状态
docker-compose ps

# 访问服务
# 前端：http://localhost
# 后端API：http://localhost/api/
# 数据库连接测试：http://localhost/api/db

# 停止服务
docker-compose down
```

## 学习资源

- [Docker官方文档](https://docs.docker.com/)
- [Docker教程 - 菜鸟教程](https://www.runoob.com/docker/docker-tutorial.html)

## 许可证

MIT
