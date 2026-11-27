FROM node:22-alpine AS build
WORKDIR /src
COPY frontend/package.json .
RUN npm install
COPY frontend/ .
RUN npm run build
FROM node:22-alpine
WORKDIR /app
COPY api-gateway/package.json .
RUN npm install --omit=dev
COPY api-gateway/server.mjs .
COPY --from=build /src/dist public
USER node
EXPOSE 3000
CMD ["npm","start"]
