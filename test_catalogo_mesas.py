import ast
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class CatalogoMesasTest(unittest.TestCase):
    def test_catalogo_mesas_literal_y_aislado(self):
        ruta = Path(__file__).resolve().with_name("catalogo_mesas.py")
        fuente = ruta.read_text(encoding="utf-8")
        arbol = ast.parse(fuente, filename=str(ruta))

        self.assertEqual(len(arbol.body), 1)
        asignacion = arbol.body[0]
        self.assertIs(type(asignacion), ast.Assign)
        self.assertEqual(len(asignacion.targets), 1)
        destino = asignacion.targets[0]
        self.assertIs(type(destino), ast.Name)
        self.assertEqual(destino.id, "ARTICULOS")
        self.assertIs(type(asignacion.value), ast.List)

        articulos = asignacion.value.elts
        self.assertEqual(len(articulos), 230)
        lineas = set()
        esperados = []
        for numero, articulo in enumerate(articulos, 1):
            with self.subTest(numero=numero):
                self.assertIs(type(articulo), ast.Tuple)
                self.assertEqual(articulo.lineno, articulo.end_lineno)
                self.assertNotIn(articulo.lineno, lineas)
                lineas.add(articulo.lineno)
                linea = fuente.splitlines()[articulo.lineno - 1].strip()
                segmento = ast.get_source_segment(fuente, articulo)
                self.assertTrue(linea.startswith(segmento))
                resto = linea[len(segmento):].split("#", 1)[0].strip()
                self.assertIn(resto, ("", ","))
                self.assertEqual(len(articulo.elts), 3)
                for campo in articulo.elts:
                    self.assertIs(type(campo), ast.Constant)
                codigo, nombre, precio = (campo.value for campo in articulo.elts)
                self.assertIs(type(codigo), str)
                self.assertIs(type(nombre), str)
                self.assertIs(type(precio), int)
                esperado = (f"M-{numero:03d}", f"Mesa {numero:03d}", 1000 + 10 * numero)
                self.assertEqual((codigo, nombre, precio), esperado)
                esperados.append(list(esperado))
        self.assertEqual(len(lineas), 230)

        # Solo se copia este catálogo; el intérprete aislado no ve el repositorio.
        with tempfile.TemporaryDirectory() as directorio:
            copia = Path(directorio) / ruta.name
            shutil.copyfile(ruta, copia)
            programa = (
                "import importlib.util, json\n"
                "spec = importlib.util.spec_from_file_location('catalogo_mesas', 'catalogo_mesas.py')\n"
                "modulo = importlib.util.module_from_spec(spec)\n"
                "spec.loader.exec_module(modulo)\n"
                "print(json.dumps(modulo.ARTICULOS))\n"
            )
            resultado = subprocess.run(
                [sys.executable, "-I", "-B", "-c", programa],
                cwd=directorio,
                capture_output=True,
                text=True,
                check=True,
            )
        self.assertEqual(json.loads(resultado.stdout), esperados)
