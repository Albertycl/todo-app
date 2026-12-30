# stage 1: build the Vue files
FROM docker.io/library/node:22-alpine AS build
WORKDIR /src
COPY package.json .
RUN npm install
COPY . .
RUN npm run build

# stage 2: keep only the built files and nginx
FROM docker.io/library/nginx:1.27-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /src/dist /usr/share/nginx/html
