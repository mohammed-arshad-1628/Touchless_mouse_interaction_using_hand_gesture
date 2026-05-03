function addUserMsg(msg) {
    let element = document.getElementById("messages");

    element.innerHTML += `
    <div style="
        text-align:right;
        margin:10px;
        padding:10px;
        background:#4CAF50;
        color:white;
        border-radius:10px;
        max-width:70%;
        margin-left:auto;">
        ${msg}
    </div>`;

    element.scrollTop = element.scrollHeight;
}

function addAppMsg(msg) {
    let element = document.getElementById("messages");

    element.innerHTML += `
    <div style="
        text-align:left;
        margin:10px;
        padding:10px;
        background:#333;
        color:white;
        border-radius:10px;
        max-width:70%;">
        ${msg}
    </div>`;

    element.scrollTop = element.scrollHeight;
}

eel.expose(addUserMsg);
eel.expose(addAppMsg);


// 🔥 SEND FUNCTION
function getUserInput() {
    let input = document.getElementById("userInput");
    let msg = input.value.trim();

    if (msg !== "") {
        input.value = "";

        addUserMsg(msg);
        eel.getUserInput(msg);
    }
}


// 🔥 BUTTON CLICK FIX
document.getElementById("userInputButton").onclick = getUserInput;

// 🔥 ENTER KEY FIX
document.getElementById("userInput").addEventListener("keydown", function(e) {
    if (e.key === "Enter") {
        getUserInput();
    }
});