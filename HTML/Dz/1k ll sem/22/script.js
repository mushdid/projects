document.addEventListener("DOMContentLoaded", function() {
    const list = document.getElementById("dynamicList");

    while (true) {
        const itemText = prompt("Введите пункт списка:");
        if (itemText === null || itemText.trim() === "") {
            break;
        }

        const listItem = document.createElement("li");
        listItem.textContent = itemText;
        listItem.classList.add("list-item");
        list.appendChild(listItem);
    }
});