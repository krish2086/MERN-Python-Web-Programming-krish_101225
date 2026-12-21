
// Example 1: Create Dynamic List

const data = ["Apple", "Banana", "Orange"];

const list = document.getElementById("fruits");

data.forEach((item) => {

    const li = document.createElement("li");

    li.innerText = item;

    list.appendChild(li);

});


// Example 2: Form Validation

document.querySelector("form").addEventListener("submit", (e) => {

    const input = document.getElementById("email");

    if (!input.value.includes("@")) {

        e.preventDefault();

        alert("Invalid email!");

    }

});
