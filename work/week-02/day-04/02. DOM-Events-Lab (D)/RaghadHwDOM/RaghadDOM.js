/*-------------------------------- Constants --------------------------------*/
const OPERATORS = ["+", "-", "*", "/"]; 
/*-------------------------------- Variables --------------------------------*/
let Input2;
let Input1;
let operator;

/*------------------------ Cached Element References ------------------------*/
const screenEl = document.getElementById("screen"); 
const buttonsEl = document.getElementById("buttons"); 

/*----------------------------- Event Listeners -----------------------------*/
buttonsEl.addEventListener("click", handleClick);

/*-------------------------------- Functions --------------------------------*/
init();

function init() {
  Input2 = "0";
  Input1 = null;
  operator = null;
  render();
}

function render() {
  screenEl.textContent = Input2;
}

function handleClick(evt) {
  const btn = evt.target;
  if (!(btn instanceof HTMLButtonElement)) return;
const value = btn.textContent.trim(); 

  if (!isNaN(value)) {             
    handleNumber(value);
  } else if (OPERATORS.includes(value)) {   
    handleOperator(value);
  } else if (value === ".") {
    handleDecimal();
  } else if (value === "=") {
    handleEquals();
  } else if (value === "C") {
    init();
  } else if (value === "DEL") {
    handleDelete();
  }

  render();
}

function handleNumber(num) {
  if (Input2 === "0" || Input2 === "-0") {
  Input2 = num;
  } else {
    Input2 += num;
  }
}

function handleDecimal() {
  if (!Input2.includes(".")) {
    Input2 += ".";
  }
}

function handleOperator(op) {
  if (operator && Input1 !== null) {
    Input2 = String(compute(Input1,operator,Input2));
  }
  Input1 = Input2;
  Input2 = "0";
  operator = op;
}

function handleEquals() {
  if (operator && Input1 !== null) {
    Input2 = String(compute(Input1,operator,Input2));
    operator = null;
    Input1 = null;
  }
}

function handleDelete() {
  Input2 = Input2.length > 1 
    ? Input2.slice(0, -1) 
    : "0";
}

function compute(a,op,b) {
  a = Number(a);
  b = Number(b);
  switch (op) {
    case"+":return a + b;
    case"-":return a - b;
    case"*":return a * b;
    case"/":return b === 0 ? "Error" : a / b;
    default:return b;
  }
}
