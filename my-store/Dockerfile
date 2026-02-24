FROM node:20-alpine

WORKDIR /app

# deps pour modules natifs (sharp, etc.)
RUN apk add --no-cache python3 make g++ libc6-compat

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

EXPOSE 1337
CMD ["npm", "run", "start"]
