function calculateArea(radius = 1) {
    return Math.PI * radius * radius;
}

console.log("Area with default radius:", calculateArea());
console.log("Area with radius 5:", calculateArea(5));
