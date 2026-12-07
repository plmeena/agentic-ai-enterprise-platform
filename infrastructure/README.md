# Infrastructure

Local dependencies are defined in `docker/compose.yaml`. Start them with:

```bash
docker compose -f docker/compose.yaml up -d
```

The AWS/Terraform area is a placeholder for environment-specific modules. Add encrypted remote state, least-privilege IAM, private networking, managed secrets and environment separation before use in shared or production accounts.
