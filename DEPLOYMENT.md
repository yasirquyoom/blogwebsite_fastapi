# FastAPI Blog - Coolify Deployment Guide

## Prerequisites

- Coolify instance running
- Git repository with this code
- Domain name (optional but recommended)

## Deployment Steps

### 1. Create New Application in Coolify

1. Log into your Coolify dashboard
2. Click "New Resource" → "Application"
3. Choose "Public Repository" and enter your Git repository URL
4. Select the branch you want to deploy (usually `main` or `master`)

### 2. Configure Build Settings

- **Build Pack**: Docker
- **Dockerfile Location**: `./Dockerfile`
- **Port**: `8000`
- **Health Check Path**: `/health`

### 3. Environment Variables

Set the following environment variables in Coolify:

```bash
ENVIRONMENT=production
SECRET_KEY=your-very-secure-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ALLOWED_ORIGINS=https://yourdomain.com
```

**Important**: Generate a secure SECRET_KEY using:
```bash
openssl rand -hex 32
```

### 4. Persistent Storage (Optional)

If you want to persist the SQLite database across deployments:

1. Go to "Storage" in your application settings
2. Add a new volume:
   - **Source**: `/data/blog-db`
   - **Destination**: `/app/blog.db`
   - **Type**: File

### 5. Domain Configuration

1. Go to "Domains" in your application settings
2. Add your domain name
3. Enable SSL/TLS (Let's Encrypt)

### 6. Deploy

1. Click "Deploy" button
2. Monitor the build logs
3. Once deployed, access your application at the configured domain

## Default Admin Account

- **Username**: admin
- **Password**: adminpassword

**Important**: Change the admin password immediately after first login!

## API Endpoints

- **API Documentation**: `https://yourdomain.com/docs` (disabled in production)
- **Health Check**: `https://yourdomain.com/health`
- **Main API**: `https://yourdomain.com/`

## Troubleshooting

### Common Issues

1. **Build Fails**: Check the build logs in Coolify dashboard
2. **Database Issues**: Ensure persistent storage is configured correctly
3. **CORS Errors**: Update `ALLOWED_ORIGINS` environment variable
4. **Authentication Issues**: Verify `SECRET_KEY` is set correctly

### Logs

View application logs in the Coolify dashboard under "Logs" section.

### Health Check

The application includes a health check endpoint at `/health` that Coolify uses to monitor the application status.

## Security Considerations

1. **Secret Key**: Use a strong, unique secret key
2. **CORS**: Configure specific allowed origins instead of "*"
3. **HTTPS**: Always use SSL/TLS in production
4. **Admin Password**: Change default admin credentials
5. **Environment Variables**: Never commit sensitive data to Git

## Scaling

The application is configured to run with Gunicorn and 4 worker processes. You can scale horizontally by:

1. Increasing the number of replicas in Coolify
2. Using an external database (PostgreSQL/MySQL) instead of SQLite
3. Adding a load balancer for multiple instances

## Database Migration

For production use, consider migrating from SQLite to PostgreSQL:

1. Set up a PostgreSQL database
2. Update `DATABASE_URL` environment variable
3. The application will automatically create tables on startup