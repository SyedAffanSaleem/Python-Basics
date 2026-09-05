// Get the display element
const display = document.getElementById('display');

// Append numbers to the display
function appendNumber(number) {
    display.value += number;
}

// Append decimal point
function appendDecimal() {
    if (!display.value.includes('.')) {
        display.value += '.';
    }
}

// Append operators
function appendOperator(operator) {
    display.value += operator;
}

// Clear the display
function clearDisplay() {
    display.value = '';
}

// Backspace functionality
function backspace() {
    display.value = display.value.slice(0, -1);
}

// Calculate result
function calculateResult() {
    try {
        // Replace % with /100
        let expression = display.value.replace(/%/g, '/100');
        display.value = eval(expression);
    } catch (error) {
        display.value = 'Error';
        setTimeout(() => {
            display.value = '';
        }, 1500);
    }
}

// Scientific functions
function calculateSin() {
    try {
        const value = parseFloat(display.value);
        display.value = Math.sin(value * Math.PI / 180); // Convert to radians
    } catch (error) {
        display.value = 'Error';
        setTimeout(() => {
            display.value = '';
        }, 1500);
    }
}

function calculateCos() {
    try {
        const value = parseFloat(display.value);
        display.value = Math.cos(value * Math.PI / 180); // Convert to radians
    } catch (error) {
        display.value = 'Error';
        setTimeout(() => {
            display.value = '';
        }, 1500);
    }
}

function calculateTan() {
    try {
        const value = parseFloat(display.value);
        display.value = Math.tan(value * Math.PI / 180); // Convert to radians
    } catch (error) {
        display.value = 'Error';
        setTimeout(() => {
            display.value = '';
        }, 1500);
    }
}

function calculateLog() {
    try {
        const value = parseFloat(display.value);
        if (value <= 0) {
            throw new Error('Invalid input for log');
        }
        display.value = Math.log10(value);
    } catch (error) {
        display.value = 'Error';
        setTimeout(() => {
            display.value = '';
        }, 1500);
    }
}

function calculateLn() {
    try {
        const value = parseFloat(display.value);
        if (value <= 0) {
            throw new Error('Invalid input for ln');
        }
        display.value = Math.log(value);
    } catch (error) {
        display.value = 'Error';
        setTimeout(() => {
            display.value = '';
        }, 1500);
    }
}

function calculateSqrt() {
    try {
        const value = parseFloat(display.value);
        if (value < 0) {
            throw new Error('Cannot calculate square root of negative number');
        }
        display.value = Math.sqrt(value);
    } catch (error) {
        display.value = 'Error';
        setTimeout(() => {
            display.value = '';
        }, 1500);
    }
}

function calculatePower() {
    try {
        const value = parseFloat(display.value);
        display.value = Math.pow(value, 2);
    } catch (error) {
        display.value = 'Error';
        setTimeout(() => {
            display.value = '';
        }, 1500);
    }
}

function appendPi() {
    display.value += Math.PI;
}

function appendE() {
    display.value += Math.E;
}

// Add keyboard support
document.addEventListener('keydown', function(event) {
    const key = event.key;
    
    if (key >= '0' && key <= '9') {
        appendNumber(key);
    } else if (key === '.') {
        appendDecimal();
    } else if (key === '+' || key === '-' || key === '*' || key === '/' || key === '%') {
        appendOperator(key);
    } else if (key === 'Enter' || key === '=') {
        calculateResult();
    } else if (key === 'Backspace') {
        backspace();
    } else if (key === 'Escape') {
        clearDisplay();
    }
});