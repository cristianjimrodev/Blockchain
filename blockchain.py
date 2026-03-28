"""
=== MI PRIMERA BLOCKCHAIN ===

Una blockchain es una lista de bloques donde cada bloque
está conectado al anterior mediante un "hash".

Un HASH es como una huella digital: si cambias cualquier
cosa del bloque, la huella cambia completamente.
Esto hace que sea casi imposible falsificar datos.
"""

import hashlib
import json
from datetime import datetime


class Block:
    """
    Un BLOQUE es la unidad básica de la blockchain.

    Piensa en él como una página de un libro contable que contiene:
    - Un número de página (index)
    - La fecha y hora en que se escribió (timestamp)
    - Las transacciones registradas (transactions)
    - La huella digital de la página anterior (previous_hash)
    - Su propia huella digital (hash)
    """

    def __init__(self, index, transactions, previous_hash):
        self.index = index
        self.timestamp = datetime.now().isoformat()
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        """
        Toma toda la información del bloque y genera una
        huella digital única (hash SHA-256).

        SHA-256 siempre produce un texto de 64 caracteres,
        sin importar cuánta información le des.
        """
        block_content = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
        }, sort_keys=True)

        return hashlib.sha256(block_content.encode()).hexdigest()

    def __repr__(self):
        return (
            f"Block #{self.index}\n"
            f"  Timestamp:     {self.timestamp}\n"
            f"  Transactions:  {self.transactions}\n"
            f"  Previous Hash: {self.previous_hash[:16]}...\n"
            f"  Hash:          {self.hash[:16]}...\n"
        )


class Blockchain:
    """
    La BLOCKCHAIN es la cadena completa de bloques.

    Reglas fundamentales:
    1. Siempre empieza con un "bloque génesis" (el primer bloque)
    2. Cada nuevo bloque apunta al hash del bloque anterior
    3. Si alguien modifica un bloque, la cadena se rompe
    """

    def __init__(self):
        self.chain = [self._create_genesis_block()]

    def _create_genesis_block(self):
        """
        El BLOQUE GÉNESIS es el primer bloque de la cadena.
        No tiene bloque anterior, así que su previous_hash es "0".
        Es como la primera página del libro contable.
        """
        return Block(
            index=0,
            transactions=[{"message": "Bloque Genesis - Inicio de la cadena"}],
            previous_hash="0"
        )

    def get_latest_block(self):
        """Devuelve el último bloque de la cadena."""
        return self.chain[-1]

    def add_block(self, transactions):
        """
        Agrega un nuevo bloque a la cadena.

        El nuevo bloque siempre referencia al hash del bloque
        anterior, formando así la "cadena".
        """
        new_block = Block(
            index=len(self.chain),
            transactions=transactions,
            previous_hash=self.get_latest_block().hash,
        )
        self.chain.append(new_block)
        return new_block

    def is_chain_valid(self):
        """
        Verifica la integridad de toda la cadena.

        Recorre cada bloque y comprueba:
        1. Que su hash sea correcto (no fue alterado)
        2. Que apunte al hash real del bloque anterior (la cadena no se rompió)
        """
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                return False, f"Block #{current.index} fue alterado"

            if current.previous_hash != previous.hash:
                return False, f"La cadena se rompió entre Block #{previous.index} y #{current.index}"

        return True, "La cadena es válida"

    def print_chain(self):
        """Muestra toda la cadena de forma legible."""
        print("=" * 50)
        print("       BLOCKCHAIN")
        print("=" * 50)
        for block in self.chain:
            print(block)
        valid, message = self.is_chain_valid()
        status = "VALIDA" if valid else "CORRUPTA"
        print(f"Estado: {status} - {message}")
        print("=" * 50)


# === DEMO: Vamos a probar nuestra blockchain ===

if __name__ == "__main__":
    # 1. Crear la blockchain (automáticamente crea el bloque génesis)
    print("Creando blockchain...\n")
    my_chain = Blockchain()

    # 2. Agregar bloques con transacciones
    my_chain.add_block([
        {"from": "Alice", "to": "Bob", "amount": 50},
        {"from": "Bob", "to": "Charlie", "amount": 25},
    ])

    my_chain.add_block([
        {"from": "Charlie", "to": "Alice", "amount": 10},
    ])

    my_chain.add_block([
        {"from": "Alice", "to": "Dave", "amount": 100},
        {"from": "Dave", "to": "Bob", "amount": 60},
        {"from": "Bob", "to": "Eve", "amount": 30},
    ])

    # 3. Mostrar la cadena completa
    my_chain.print_chain()

    # 4. Intentar hackear la blockchain
    print("\n--- INTENTANDO HACKEAR LA BLOCKCHAIN ---\n")
    print("Modificando la transacción del Block #1...")
    my_chain.chain[1].transactions = [{"from": "Alice", "to": "Hacker", "amount": 99999}]

    # 5. Verificar: la cadena detecta la manipulación
    valid, message = my_chain.is_chain_valid()
    print(f"Resultado: {message}")
    print("La blockchain detectó el fraude!\n")
