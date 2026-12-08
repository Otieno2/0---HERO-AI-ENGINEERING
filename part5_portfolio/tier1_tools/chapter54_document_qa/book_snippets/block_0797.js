const byId = (id) => document.getElementById(id);

function headers(extra = {}) {
    const token = byId("token").value.trim();
    return token
        ? { ...extra, Authorization: `Bearer ${token}` }
        : extra;
}

async function api(path, options = {}) {
    const response = await fetch(path, {
        ...options,
        headers: headers(options.headers || {})
    });
    const body = await response.json().catch(() => ({}));
    if (!response.ok) {
        throw new Error(body.detail || `Request failed with status ${response.status}`);
    }
    return body;
}
