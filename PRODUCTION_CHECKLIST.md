# Production Deployment Checklist

## Pre-Deployment Checklist

### ✅ Security
- [ ] Generate and set a strong `SECRET_KEY` environment variable
- [ ] Configure `ALLOWED_ORIGINS` with specific domains (not "*")
- [ ] Change default admin password after first login
- [ ] Ensure `.env` files are not committed to Git
- [ ] Review and update all default credentials

### ✅ Environment Configuration
- [ ] Set `ENVIRONMENT=production`
- [ ] Configure all required environment variables:
  - [ ] `SECRET_KEY`
  - [ ] `ALGORITHM`
  - [ ] `ACCESS_TOKEN_EXPIRE_MINUTES`
  - [ ] `ALLOWED_ORIGINS`
- [ ] Verify environment variables are properly loaded

### ✅ Database
- [ ] Database initialization script works correctly
- [ ] Consider migrating to PostgreSQL for production
- [ ] Set up database backups if using persistent storage
- [ ] Test database connectivity

### ✅ Application
- [ ] All dependencies are pinned to specific versions
- [ ] Health check endpoint (`/health`) is working
- [ ] API documentation is disabled in production
- [ ] CORS is properly configured
- [ ] Application starts without errors

### ✅ Docker & Deployment
- [ ] Dockerfile builds successfully
- [ ] Docker image runs without errors
- [ ] Start script (`start.sh`) is executable
- [ ] Gunicorn configuration is appropriate for your load
- [ ] Container health checks are working

### ✅ Coolify Configuration
- [ ] Repository is accessible by Coolify
- [ ] Build pack is set to Docker
- [ ] Port is configured to 8000
- [ ] Health check path is set to `/health`
- [ ] Environment variables are set in Coolify
- [ ] Domain is configured (if applicable)
- [ ] SSL/TLS is enabled

## Post-Deployment Checklist

### ✅ Verification
- [ ] Application is accessible via configured domain
- [ ] Health check endpoint returns 200 OK
- [ ] User registration works
- [ ] User login works
- [ ] JWT token generation and validation works
- [ ] CRUD operations for posts work
- [ ] Admin endpoints are accessible to admin users
- [ ] CORS headers are present in responses

### ✅ Security Verification
- [ ] API documentation is not accessible in production
- [ ] Default admin password has been changed
- [ ] HTTPS is working (if domain is configured)
- [ ] Environment variables are not exposed in logs
- [ ] Error messages don't reveal sensitive information

### ✅ Performance & Monitoring
- [ ] Application responds within acceptable time limits
- [ ] Memory usage is within expected ranges
- [ ] CPU usage is reasonable under normal load
- [ ] Logs are being generated and accessible
- [ ] Health checks are passing consistently

### ✅ Backup & Recovery
- [ ] Database backup strategy is in place (if using persistent storage)
- [ ] Recovery procedures are documented
- [ ] Rollback plan is prepared

## Common Issues & Solutions

### Build Failures
- Check Dockerfile syntax
- Verify all files are present in build context
- Check requirements.txt for version conflicts

### Runtime Errors
- Check environment variables are set correctly
- Verify database initialization completed
- Check application logs for specific errors

### Authentication Issues
- Verify SECRET_KEY is set and consistent
- Check token expiration settings
- Ensure password hashing is working

### CORS Issues
- Verify ALLOWED_ORIGINS includes your domain
- Check that preflight requests are handled
- Ensure credentials are allowed if needed

## Emergency Contacts

- **Repository**: [Your Git Repository URL]
- **Coolify Dashboard**: [Your Coolify URL]
- **Domain**: [Your Application Domain]
- **Admin Contact**: [Your Contact Information]

## Version Information

- **Application Version**: 1.0.0
- **Python Version**: 3.11
- **FastAPI Version**: 0.104.x
- **Deployment Date**: [Fill in deployment date]
- **Last Updated**: [Fill in last update date]