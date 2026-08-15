document.body.style.backgroundColor = "green";
let h1 = document.getElementById("head");
console.log(h1);
h1.style.color = "red";


let h2 = document.getElementsByClassName("head2")[0];
console.log(h2);
console.dir(h2);
h2.style.color = "white";

let paragraphs = document.getElementsByTagName("p");
console.dir(paragraphs);

let firstelement = document.querySelector("p");
console.dir(firstelement);
let elements = document.querySelectorAll("p");
console.dir(elements);
elements.forEach((element) => {
  element.style.backgroundColor = "blue";
});

let class2 = document.querySelector(".head2");
console.dir(class2);

let id1 = document.querySelector("#head");
console.dir(id1);

console.dir(document.body.firstChild);
let h = document.querySelector("h2");

console.dir(h2.innerText);

h2.innerText = h2.innerText +" from Apna College students";
// !-- !DOM Manipulation

// !Properties

// !. tagName : returns tag for element nodes

// !. innerText : returns the text content of the element and all its children

// !. innerHTML : returns the plain text or HTML contents in the element

// !. textContent : returns textual content even for hidden elements -->
