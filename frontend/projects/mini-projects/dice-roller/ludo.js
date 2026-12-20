// 1. Select the button
const rollBtn = document.getElementById("rollBtn");


// 2. Listen for a click
rollBtn.addEventListener("click", function() {

    // 3. Generate a random number
    const diceNumber = Math.floor(Math.random() * 6) + 1 ;


    // 4. Select the result element
    const result = document.getElementById("result");


    // 5. Display the number
    result.textContent = diceNumber;

});