function calculator() {
  const a = parseFloat(prompt("Enter first number:"));
  const operator = prompt("Enter operator (+, -, *, /):");
  const b = parseFloat(prompt("Enter second number:"));

  let result;

  switch (operator) {
    case '+':
      result = a + b;
      break;
    case '-':
      result = a - b;
      break;
    case '*':
      result = a * b;
      break;
    case '/':
      result = b !== 0 ? a / b : "Error: Division by zero";
      break;
    default:
      result = "Invalid operator";
  }

  console.log(`Result: ${result}`);
}

calculator();
