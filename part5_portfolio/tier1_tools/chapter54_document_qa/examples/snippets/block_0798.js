byId("upload").addEventListener("click", async () => {
    const file = byId("document").files[0];
    if (!file) {
        statusBox.textContent = "Choose a file first.";
        return;
    }

    const form = new FormData();
    form.append("file", file, file.name);

    try {
        const result = await api("/v1/documents", {
            method: "POST",
            body: form
        });
        statusBox.textContent = `${result.filename}: indexed ${result.chunks_indexed} chunks.`;
        await refreshDocuments();
    } catch (error) {
        statusBox.textContent = error.message;
    }
});
