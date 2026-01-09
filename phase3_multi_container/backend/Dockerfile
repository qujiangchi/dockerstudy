# 第一阶段：构建环境
FROM python:3.9-slim as builder

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# 第二阶段：运行环境
FROM python:3.9-alpine

WORKDIR /app

# 从构建阶段复制依赖
COPY --from=builder /root/.local /root/.local
# 将依赖添加到PATH
ENV PATH=/root/.local/bin:$PATH

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
