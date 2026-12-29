# Stage 1: Build Next.js static export
FROM node:20-alpine AS builder

WORKDIR /app

# Copy application source code (.dockerignore excludes node_modules, .next, out, docs, android, APK...)
COPY . .

# Reuse node_modules and .next/cache across releases when dependencies did not change
# (bumping "version" in package.json alone will not trigger a full npm reinstall).
RUN --mount=type=cache,target=/root/.npm \
    --mount=type=cache,id=teacher-ai-node-modules,target=/app/node_modules \
    --mount=type=cache,id=teacher-ai-next-cache,target=/app/.next/cache \
    DEPS_HASH="$(node -e 'const fs=require("fs"),c=require("crypto");const strip=f=>{const o=JSON.parse(fs.readFileSync(f,"utf8"));delete o.version;if(o.packages&&o.packages[""])delete o.packages[""].version;return JSON.stringify(o);};console.log(c.createHash("sha256").update(strip("package.json")).update(strip("package-lock.json")).digest("hex"));')" && \
    if [ "$(cat /app/node_modules/.teacher-ai-deps-hash 2>/dev/null || true)" != "$DEPS_HASH" ]; then \
      echo "Dependencies changed ($DEPS_HASH) — running npm ci"; \
      npm ci --no-audit --no-fund && \
      echo "$DEPS_HASH" > /app/node_modules/.teacher-ai-deps-hash; \
    else \
      echo "Dependencies unchanged ($DEPS_HASH) — reusing cached node_modules"; \
    fi && \
    npm run build

# Stage 2: Serve static files with Nginx
FROM nginx:alpine

# Copy custom Nginx configuration
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy exported static files
COPY --from=builder /app/out /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
