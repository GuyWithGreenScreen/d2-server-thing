import { createFile, editFile, getFile, getFiles } from "../core/main.js"


let currentImage = "";

document.addEventListener("DOMContentLoaded", async () => {

    const createForm = document.getElementById("createFileForm");
    console.log(createForm);


    createForm.addEventListener("submit", handleCreate);

    const file_selector = document.getElementById("file_select");


    await updateFileList();


    file_selector.addEventListener("input", updateFileText);

    const imgZoom = document.getElementById("imgZoom");
    
    imgZoom.addEventListener("input", changeZoom);


    const editForm = document.getElementById("editFileForm");

    editForm.addEventListener("submit", handleEdit);


    //init();
});

function changeZoom(event) {
    const img = document.getElementById("imageSVG");
    img.style.maxWidth = event.target.value + "vh";

}

async function handleCreate(event) {
    event.preventDefault();
    console.log(document.getElementById("nFile").value);
    const file = await createFile(document.getElementById("nFile").value);

    if (file["response"] == "accept") {
        alert("File Created Successfully!");
        await updateFileList();
    } else {
        alert("Error while creating file!\n"+file["error"]);
    }
}

async function handleEdit(event) {
    event.preventDefault();
    const selectorVal = document.getElementById("file_select").value;

    const contents = document.getElementById("textEditArea").value;
    console.log(selectorVal);
    console.log(contents);
    
    const file = await editFile(selectorVal, contents);

    if (file["response"] == "accept") {
        const img = document.getElementById("imageSVG");
        img.src = `../../files/${currentImage}?t=` + Date.now();
    } else {
        alert("Error while editing file!\n"+file["error"]);
    }
}

async function updateFileList() {
    const selector = document.getElementById("file_select");

    selector.replaceChildren();

    const allFiles = await getFiles();

    const arr = Array.from(allFiles["dat"]);

    if (allFiles["response"] == "accept") {
        for (const value in arr) {

            console.log(arr[value]);

            const fileOption = document.createElement("option");

            fileOption.textContent = arr[value];
            fileOption.value = arr[value];

            console.log(fileOption);

            selector.appendChild(fileOption);
        }
    } else {
        alert("Error while fetching files!\n"+allFiles["error"]);
    }
}


async function updateFileText() {
    const selector = document.getElementById("file_select");
    
    const fileContent = await getFile(selector.value);

    if (fileContent["response"] == "accept") {
        const textArea = document.getElementById("textEditArea");
        textArea.value = fileContent["dat"]["fileContent"];

        const imageSVG = document.getElementById("imageSVG");
        imageSVG.src = "../../files/" + fileContent["dat"]["imageLocation"];
        currentImage = "../../files/" + fileContent["dat"]["imageLocation"];
    } else {
        alert("Error while fetching file!\n"+fileContent["error"]);
    }
}