class NodoBinario:
    def __init__(self, elemento, padre=None):
        self.elemento = elemento
        self.izquierda = None
        self.derecha = None
        self.padre = padre

class Arbol:
    def __init__(self, esMenorFunction=lambda x, y: x < y):
        self.raiz = None
        self.esMenor = esMenorFunction

    # ---------------------------------------------------------
    # 1. BÚSQUEDA (Search)
    # ---------------------------------------------------------
    def buscar(self, elemento):
        """Retorna el nodo si existe, o None si no."""
        return self._buscar_recursivo(self.raiz, elemento)

    def _buscar_recursivo(self, nodo, elemento):
        if nodo is None or nodo.elemento == elemento:
            return nodo
        
        if self.esMenor(elemento, nodo.elemento):
            return self._buscar_recursivo(nodo.izquierda, elemento)
        else:
            return self._buscar_recursivo(nodo.derecha, elemento)

    def existe(self, elemento):
        """Devuelve True o False."""
        return self.buscar(elemento) is not None

    # ---------------------------------------------------------
    # 2. INSERCIÓN (Insert)
    # ---------------------------------------------------------
    def agregar(self, elemento):
        if self.raiz is None:
            self.raiz = NodoBinario(elemento)
        else:
            self._agregar_recursivo(self.raiz, elemento)

    def _agregar_recursivo(self, nodo_actual, elemento):
        if self.esMenor(elemento, nodo_actual.elemento):
            # Ir a la izquierda
            if nodo_actual.izquierda is None:
                nodo_actual.izquierda = NodoBinario(elemento, padre=nodo_actual)
            else:
                self._agregar_recursivo(nodo_actual.izquierda, elemento)
        else:
            # Ir a la derecha
            if nodo_actual.derecha is None:
                nodo_actual.derecha = NodoBinario(elemento, padre=nodo_actual)
            else:
                self._agregar_recursivo(nodo_actual.derecha, elemento)

    # ---------------------------------------------------------
    # 3. ELIMINACIÓN (Delete)
    # ---------------------------------------------------------
    def eliminar(self, elemento):
        nodo_a_eliminar = self.buscar(elemento)
        if nodo_a_eliminar:
            self._eliminar_nodo(nodo_a_eliminar)

    def _eliminar_nodo(self, nodo):
        # Caso 1: Hoja (sin hijos)
        if nodo.izquierda is None and nodo.derecha is None:
            self._reemplazar_en_padre(nodo, None)
        
        # Caso 2: Tiene dos hijos (Complejo: buscar sucesor)
        elif nodo.izquierda and nodo.derecha:
            sucesor = self._minimo_nodo(nodo.derecha)
            nodo.elemento = sucesor.elemento # Copiamos valor
            self._eliminar_nodo(sucesor)     # Eliminamos el sucesor original
            
        # Caso 3: Tiene un solo hijo (Izquierdo o Derecho)
        else:
            hijo = nodo.izquierda if nodo.izquierda else nodo.derecha
            self._reemplazar_en_padre(nodo, hijo)

    # --- Helpers internos para eliminación ---
    
    def _reemplazar_en_padre(self, nodo, nuevo_hijo):
        """Desconecta el nodo y conecta su hijo al abuelo (padre del nodo)."""
        if nuevo_hijo:
            nuevo_hijo.padre = nodo.padre
            
        if nodo.padre is None: # El nodo es la raiz
            self.raiz = nuevo_hijo
        elif nodo == nodo.padre.izquierda: # Es hijo izquierdo
            nodo.padre.izquierda = nuevo_hijo
        else: # Es hijo derecho
            nodo.padre.derecha = nuevo_hijo

    def _minimo_nodo(self, nodo):
        """Busca el valor más pequeño a partir de un nodo (todo a la izquierda)."""
        actual = nodo
        while actual.izquierda is not None:
            actual = actual.izquierda
        return actual