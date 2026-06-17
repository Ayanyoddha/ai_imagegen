async function generateImage() {

    let prompt =
        document.getElementById("prompt").value;

    let response = await fetch(
        "/generate-image",
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                prompt: prompt
            })
        }
    );

    let data = await response.json();

    document.getElementById("result").src =
        data.image_url + "?t=" + new Date().getTime();
}