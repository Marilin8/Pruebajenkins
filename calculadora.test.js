const {
    sumar,
    restar,
    multiplicar,
    dividir
} = require("./calculadora");

test("2 + 3 debe dar 5", () => {
    expect(sumar(2, 3)).toBe(5);
});

test("10 - 4 debe dar 6", () => {
    expect(restar(10, 4)).toBe(6);
});

test("5 x 5 debe dar 25", () => {
    expect(multiplicar(5, 5)).toBe(25);
});

test("20 / 4 debe dar 5", () => {
    expect(dividir(20, 4)).toBe(5);
});

test("dividir entre cero debe mostrar Error", () => {
    expect(dividir(10, 0)).toBe("Error");
});