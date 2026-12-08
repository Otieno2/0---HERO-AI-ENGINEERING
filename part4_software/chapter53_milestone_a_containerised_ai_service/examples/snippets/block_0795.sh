# Create the local secret directory and file (use a generated test token).
mkdir -p secrets
python -c "import secrets; print(secrets.token_urlsafe(32))" > secrets/api_token.txt

# Validate Compose syntax before starting services.
docker compose -f compose.production.yaml config

# Build and start the stack.
docker compose -f compose.production.yaml build
docker compose -f compose.production.yaml up -d

# Inspect running containers and logs.
docker compose -f compose.production.yaml ps
docker compose -f compose.production.yaml logs --tail=100 api
