# FROM node:16-alpine

# ADD frontend /app

# WORKDIR /app

# RUN npm install 

# ENTRYPOINT [ "npm" ]

# CMD [ "start" ]
FROM node:18

WORKDIR /app

COPY package*.json ./

RUN npm install

COPY . .

EXPOSE 3000

CMD ["node", "app.js"]