# VPS Deployment Guide

## 🌐 Overview

This guide will help you deploy the RFID Card Management System on a VPS server (Ubuntu/Debian).

## 📋 Prerequisites

- VPS with Ubuntu 20.04+ or Debian 10+
- Root or sudo access
- Domain name (optional but recommended)
- ESP8266 with internet connection

## 🚀 Quick Deploy

### Step 1: Connect to Your VPS

```bash
ssh root@your-vps-ip
```

### Step 2: Run Auto-Install Script

```bash
# Download and run the installation script
curl -o install.sh https://raw.githubusercontent.com/YOUR_REPO/main/deploy/install.sh
chmod +x install.sh
./install.sh
```

Or follow the manual steps below.

## 🔧 Manual Installation

### 1. Update System

```bash
sudo apt update
sudo apt upgrade -y
```

### 2. Install Node.js

```bash
# Install Node.js 18.x
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# Verify installation
node --version
npm --version
```

### 3. Install PM2 (Process Manager)

```bash
sudo npm install -g pm2
```

### 4. Install Mosquitto MQTT Broker

```bash
sudo apt install -y mosquitto mosquitto-clients
sudo systemctl enable mosquitto
sudo systemctl start mosquitto
```

### 5. Configure Mosquitto

```bash
sudo nano /etc/mosquitto/mosquitto.conf
```

Add these lines:

```conf
listener 1883
allow_anonymous true

# For secure connection (optional)
# listener 8883
# cafile /etc/mosquitto/ca_certificates/ca.crt
# certfile /etc/mosquitto/certs/server.crt
# keyfile /etc/mosquitto/certs/server.key
```

Restart Mosquitto:

```bash
sudo systemctl restart mosquitto
```

### 6. Clone Your Repository

```bash
cd /opt
sudo git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git rfid-system
cd rfid-system/backend
```

### 7. Install Dependencies

```bash
npm install
```

### 8. Configure Environment

Create `.env` file:

```bash
nano .env
```

Add:

```env
PORT=3001
MQTT_BROKER=mqtt://localhost
TEAM_ID=team_blink01
NODE_ENV=production
```

### 9. Update Backend Configuration

Edit `backend/server.js`:

```javascript
const PORT = process.env.PORT || 3001;
const MQTT_BROKER = process.env.MQTT_BROKER || "mqtt://localhost";
```

### 10. Start with PM2

```bash
cd /opt/rfid-system/backend
pm2 start server.js --name rfid-backend
pm2 save
pm2 startup
```

### 11. Configure Firewall

```bash
# Allow SSH
sudo ufw allow 22/tcp

# Allow HTTP/HTTPS
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# Allow MQTT
sudo ufw allow 1883/tcp

# Allow Node.js app
sudo ufw allow 3001/tcp

# Enable firewall
sudo ufw enable
```

### 12. Install Nginx (Reverse Proxy)

```bash
sudo apt install -y nginx
```

Create Nginx configuration:

```bash
sudo nano /etc/nginx/sites-available/rfid-system
```

Add:

```nginx
server {
    listen 80;
    server_name your-domain.com;  # Replace with your domain or VPS IP

    location / {
        proxy_pass http://localhost:3001;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    # WebSocket support
    location /ws {
        proxy_pass http://localhost:3001;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "Upgrade";
        proxy_set_header Host $host;
    }
}
```

Enable the site:

```bash
sudo ln -s /etc/nginx/sites-available/rfid-system /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 13. Install SSL Certificate (Optional but Recommended)

```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

## 📱 Update ESP8266 Configuration

Edit `esp8266/main.py` on your ESP8266:

```python
# Replace with your VPS IP or domain
MQTT_BROKER = "your-vps-ip"  # or "your-domain.com"
```

Upload to ESP8266:

```bash
python -m mpremote connect COM3 cp esp8266/main.py :main.py
```

## 🔍 Verify Installation

### Check Services

```bash
# Check PM2
pm2 status

# Check Mosquitto
sudo systemctl status mosquitto

# Check Nginx
sudo systemctl status nginx
```

### Test MQTT

```bash
# Subscribe to test topic
mosquitto_sub -h localhost -t "test/topic" &

# Publish test message
mosquitto_pub -h localhost -t "test/topic" -m "Hello MQTT"
```

### Test Backend

```bash
curl http://localhost:3001
```

### Access Dashboard

Open browser:
```
http://your-vps-ip
# or
http://your-domain.com
```

## 📊 Monitoring

### View Logs

```bash
# Backend logs
pm2 logs rfid-backend

# Mosquitto logs
sudo tail -f /var/log/mosquitto/mosquitto.log

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### PM2 Monitoring

```bash
pm2 monit
```

## 🔄 Updates and Maintenance

### Update Application

```bash
cd /opt/rfid-system
git pull
cd backend
npm install
pm2 restart rfid-backend
```

### Backup

```bash
# Backup script
sudo nano /opt/backup.sh
```

Add:

```bash
#!/bin/bash
BACKUP_DIR="/opt/backups"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR
tar -czf $BACKUP_DIR/rfid-system-$DATE.tar.gz /opt/rfid-system
find $BACKUP_DIR -mtime +7 -delete
```

Make executable and add to cron:

```bash
sudo chmod +x /opt/backup.sh
sudo crontab -e
```

Add:
```
0 2 * * * /opt/backup.sh
```

## 🔒 Security Best Practices

### 1. Change Default Ports

Edit `backend/server.js` to use a non-standard port.

### 2. Enable MQTT Authentication

Edit `/etc/mosquitto/mosquitto.conf`:

```conf
allow_anonymous false
password_file /etc/mosquitto/passwd
```

Create password file:

```bash
sudo mosquitto_passwd -c /etc/mosquitto/passwd admin
sudo systemctl restart mosquitto
```

Update ESP8266 and backend to use credentials.

### 3. Use Environment Variables

Never commit sensitive data. Use `.env` file:

```env
MQTT_USERNAME=admin
MQTT_PASSWORD=your_secure_password
```

### 4. Regular Updates

```bash
sudo apt update && sudo apt upgrade -y
```

## 🌍 Domain Configuration

### Point Domain to VPS

Add A record in your domain DNS:

```
Type: A
Name: @
Value: YOUR_VPS_IP
TTL: 3600
```

For subdomain:

```
Type: A
Name: rfid
Value: YOUR_VPS_IP
TTL: 3600
```

## 📈 Scaling

### Multiple ESP8266 Devices

Each ESP8266 should have a unique `client_id`:

```python
client_id = f"{TEAM_ID}_esp_{DEVICE_ID}"
```

### Load Balancing

For high traffic, use multiple backend instances:

```bash
pm2 start server.js -i max --name rfid-backend
```

## 🆘 Troubleshooting

### Backend Not Starting

```bash
pm2 logs rfid-backend
```

### MQTT Connection Failed

```bash
sudo systemctl status mosquitto
sudo tail -f /var/log/mosquitto/mosquitto.log
```

### Nginx Issues

```bash
sudo nginx -t
sudo systemctl status nginx
```

### Port Already in Use

```bash
sudo lsof -i :3001
sudo kill -9 PID
```

## 📞 Support

For issues:
1. Check logs: `pm2 logs rfid-backend`
2. Check system status: `pm2 status`
3. Review documentation
4. Open GitHub issue

---

**Next Steps:**
- Set up monitoring (Grafana, Prometheus)
- Add database (MongoDB, PostgreSQL)
- Implement user authentication
- Add API rate limiting
- Set up automated backups
