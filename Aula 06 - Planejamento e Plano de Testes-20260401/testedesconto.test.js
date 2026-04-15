

function calcularDesconto(valor) {
    return valor * 0.9;
}

test('Deve aplicar 10% de desconto em um valor de 100 reais corretamente', () => {
    const valorOriginal = 100.00;
    const resultado = calcularDesconto(valorOriginal);
    expect(resultado).toBe(90.00);
});