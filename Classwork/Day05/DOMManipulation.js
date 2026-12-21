
// 1. Creating Elements

const newDiv = document.createElement("div");

newDiv.textContent = "Hello World";

// Add to DOM
document.body.appendChild(newDiv);


// 2. Insert at specific position

const parent = document.getElementById("parent");

const referenceElement = document.getElementById("reference");

parent.insertBefore(newDiv, referenceElement);


// 3. Modifying Contents

const element = document.getElementById("content");

element.innerHTML = "<strong>Warning!</strong>";

element.innerText = "Plain text only";


// 4. Modifying Attributes

element.setAttribute("data-id", "123");

const id = element.getAttribute("data-id");

console.log(id);

element.removeAttribute("data-id");


// 5. Modifying Styles

element.style.color = "red";

element.style.fontSize = "16px";


// 6. Modifying Classes

element.className = "myclass";

element.classList.add("active");

element.classList.remove("hidden");

element.classList.toggle("visible");
