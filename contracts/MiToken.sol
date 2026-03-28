// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

/**
 * MI PRIMER TOKEN (CRIPTOMONEDA)
 *
 * Este contrato implementa una criptomoneda básica.
 * Cada token es un número en un registro (como un saldo bancario).
 *
 * Conceptos clave de Solidity:
 * - "contract" = clase (como en Python/JS)
 * - "mapping"  = diccionario/hashmap
 * - "msg.sender" = quien está llamando la función (la wallet que firmó)
 * - "event" = un log que queda grabado en la blockchain para siempre
 * - "require" = si la condición es falsa, la transacción se revierte
 */
contract MiToken {
    // Nombre y símbolo de nuestra criptomoneda
    string public name = "MiToken";
    string public symbol = "MTK";

    // Supply total de tokens en existencia
    uint256 public totalSupply;

    // Quién creó el contrato (tiene permisos especiales)
    address public owner;

    // El "libro contable": dirección → saldo
    // Esto es la blockchain en acción: un registro inmutable de quién tiene qué
    mapping(address => uint256) public balanceOf;

    // Eventos: quedan grabados en la blockchain para siempre
    // Las apps externas pueden "escuchar" estos eventos
    event Transfer(address indexed from, address indexed to, uint256 amount);
    event Mint(address indexed to, uint256 amount);

    /**
     * Constructor: se ejecuta UNA SOLA VEZ cuando el contrato se despliega.
     * Crea el supply inicial y se lo da al creador.
     */
    constructor(uint256 initialSupply) {
        owner = msg.sender;
        totalSupply = initialSupply;
        balanceOf[msg.sender] = initialSupply;
        emit Mint(msg.sender, initialSupply);
    }

    /**
     * Transferir tokens de tu wallet a otra.
     *
     * msg.sender es automáticamente quien firmó la transacción
     * con su clave privada — no puedes transferir tokens de otro.
     * Esto es la WALLET en acción.
     */
    function transfer(address to, uint256 amount) public {
        require(to != address(0), "No puedes enviar a la direccion cero");
        require(balanceOf[msg.sender] >= amount, "Saldo insuficiente");

        balanceOf[msg.sender] -= amount;
        balanceOf[to] += amount;

        emit Transfer(msg.sender, to, amount);
    }

    /**
     * Crear nuevos tokens (solo el dueño del contrato puede).
     * Esto es como "imprimir dinero" — aumenta el supply total.
     */
    function mint(address to, uint256 amount) public {
        require(msg.sender == owner, "Solo el owner puede crear tokens");

        totalSupply += amount;
        balanceOf[to] += amount;

        emit Mint(to, amount);
    }
}
