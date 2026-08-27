"""Verifica el orden de aplicación de los descuentos.

El README y el docstring de `carrito.descuentos` documentan que los cupones
porcentuales se aplican ANTES que los vales de monto fijo.
"""

from carrito.descuentos import total_con_descuentos
from carrito.modelo import Cupon, Linea, Pedido, Producto


def test_cupon_porcentual_se_aplica_antes_que_vale_de_monto_fijo():
    producto = Producto(sku="1", nombre="Producto", precio=1000)
    pedido = Pedido(
        numero=1,
        lineas=[Linea(producto=producto, cantidad=1)],
        cupones=[
            Cupon(codigo="10OFF", tipo="porcentaje", valor=10),
            Cupon(codigo="VALE200", tipo="monto", valor=200),
        ],
    )

    # Subtotal: 1000
    # 1. Cupón porcentual (10%): 1000 - 100 = 900
    # 2. Vale de monto fijo ($200): 900 - 200 = 700
    assert total_con_descuentos(pedido) == 700
