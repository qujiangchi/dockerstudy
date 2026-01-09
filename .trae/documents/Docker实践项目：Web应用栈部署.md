# Docker实践项目：从零开始的Web应用容器化

## 环境检测结果
- 操作系统：Linux Ubuntu 20.04 (内核 5.15.0-164-generic)
- Docker版本：29.1.3 ✅
- Docker Compose版本：1.29.2 ✅
- 内存：7.1Gi（可用5.3Gi）
- 磁盘：40G（可用25G）
- CPU：4核 Intel Xeon Platinum
- 虚拟化：支持KVM全虚拟化 ✅

## 项目目标
通过循序渐进的实践，掌握Docker核心概念和常用操作，最终能够独立构建和部署多容器Web应用。

## 学习路径

### 阶段1：Docker基础（镜像与容器）

#### 任务1：Docker基础命令练习
- 学习目标：熟悉Docker CLI基本命令
- 实践内容：
  - 搜索和拉取镜像（nginx、ubuntu、alpine）
  - 查看本地镜像列表
  - 运行和管理容器
  - 查看容器日志和状态
  - 进入容器内部操作
  - 删除容器和镜像

#### 任务2：自定义镜像构建（Dockerfile）
- 学习目标：掌握Dockerfile编写和镜像构建
- 实践内容：
  - 创建简单HTML页面
  - 编写Dockerfile，基于nginx镜像定制
  - 使用docker build构建镜像
  - 测试运行自定义镜像

### 阶段2：Docker进阶（网络与数据）

#### 任务3：容器网络配置
- 学习目标：理解Docker网络模型
- 实践内容：
  - 查看和创建Docker网络
  - 运行容器时指定网络
  - 测试容器间通信
  - 端口映射配置

#### 任务4：数据持久化
- 学习目标：掌握Docker数据管理
- 实践内容：
  - 使用 volumes 实现数据持久化
  - 使用 bind mounts 实现主机文件共享
  - 测试容器重启后数据保留

### 阶段3：多容器应用（Docker Compose）

#### 任务5：Flask + MySQL 应用构建
- 学习目标：构建前后端分离的Web应用
- 实践内容：
  - 创建Flask后端应用
  - 编写requirements.txt
  - 编写后端Dockerfile
  - 设计数据库结构

#### 任务6：使用Docker Compose编排
- 学习目标：掌握Docker Compose使用
- 实践内容：
  - 编写docker-compose.yml
  - 定义三个服务：前端(nginx)、后端(flask)、数据库(mysql)
  - 配置服务间依赖关系
  - 配置网络和数据卷
  - 一键启动和停止应用

### 阶段4：项目优化与部署

#### 任务7：镜像优化
- 学习目标：优化Docker镜像大小和构建速度
- 实践内容：
  - 使用多阶段构建
  - 清理不必要的依赖
  - 使用更轻量级的基础镜像

#### 任务8：容器监控与日志
- 学习目标：掌握容器监控和日志管理
- 实践内容：
  - 使用docker stats查看容器资源使用情况
  - 配置集中化日志
  - 学习基本的容器健康检查

## 项目结构
```
dockerstudy/
├── phase1_basics/              # 阶段1：Docker基础
│   ├── dockerfile_basic/       # 基础Dockerfile练习
│   └── commands/               # 命令练习文档
├── phase2_advanced/            # 阶段2：Docker进阶
│   ├── networking/             # 网络配置练习
│   └── data_management/        # 数据持久化练习
└── phase3_multi_container/     # 阶段3：多容器应用
    ├── frontend/               # 前端服务
    │   ├── Dockerfile
    │   └── index.html
    ├── backend/                # 后端服务
    │   ├── Dockerfile
    │   ├── app.py
    │   └── requirements.txt
    └── docker-compose.yml      # Compose配置文件
```

## 预期成果
1. 熟练掌握Docker核心命令
2. 能够独立编写Dockerfile构建自定义镜像
3. 理解Docker网络和数据管理机制
4. 能够使用Docker Compose编排多容器应用
5. 构建并部署一个完整的Web应用栈

## 开始实践
我们将从阶段1开始，逐步完成所有任务，每完成一个任务都会有对应的学习总结和验证步骤，确保你真正掌握所学知识。