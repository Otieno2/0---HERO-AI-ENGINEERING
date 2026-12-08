def build_tenant_filter(authenticated_tenant_id: str) -> dict:
    if not authenticated_tenant_id.strip():
        raise ValueError("An authenticated tenant is required.")

    return {"tenant_id": authenticated_tenant_id}
