FROM node:20-alpine

WORKDIR /app

COPY package.json package-lock.json ./
RUN npm install

# Встановлюємо Angular CLI глобально, щоб працював ng serve
RUN npm install -g @angular/cli

COPY . .

# ng serve слухатиме всі IP, щоб прокинути порт назовні
CMD ["ng", "serve", "--host", "0.0.0.0", "--port", "4200", "--disable-host-check"]
