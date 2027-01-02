"""Valida los casos de casos/fuente/*.py y genera los archivos que lee la app.

Uso: python construir.py
Los casos se leen como datos (no se ejecuta su código).
"""
import ast, base64, json, pathlib, re, sys

TEMAS = ["real", "medieval", "cyberpunk", "poderes"]
DIFICULTADES = ["bebe", "facil", "media", "dificil", "extrema", "L"]
RAIZ = pathlib.Path(__file__).parent / "casos"


def leer(ruta):
    for nodo in ast.parse(ruta.read_text(encoding="utf-8")).body:
        if isinstance(nodo, ast.Assign) and any(getattr(t, "id", "") == "CASO" for t in nodo.targets):
            return ast.literal_eval(nodo.value)
    raise ValueError("falta la variable CASO")


def validar(c):
    for k in ["id", "titulo", "dificultad", "intro", "mundo", "escena", "pericias", "sospechosos", "solucion"]:
        assert k in c, f"falta '{k}'"
    assert re.fullmatch(r"[a-z0-9-]+", c["id"]), "el id solo admite minúsculas, números y guiones"
    assert c["dificultad"] in DIFICULTADES, f"dificultad debe ser una de {DIFICULTADES}"
    for p in c["escena"] + c["pericias"]:
        assert all(k in p for k in ("id", "nombre", "texto")), f"prueba incompleta: {p}"
    assert all(isinstance(p.get("espera"), int) for p in c["pericias"]), "cada pericia necesita 'espera'"
    assert c.get("tema", "real") in TEMAS, f"tema debe ser uno de {TEMAS}"
    pruebas = [p["id"] for p in c["escena"] + c["pericias"]]
    for p in c["pericias"]:
        assert set(p.get("pista", {}).get("escena", [])) <= set(pruebas), f"{p['id']}: pista con una escena que no existe"
        assert set(p.get("requiere", [])) <= set(pruebas), f"{p['id']}: requiere una prueba que no existe"
    assert len(pruebas) == len(set(pruebas)), "hay ids de prueba repetidos"
    for s in c["sospechosos"]:
        for k in ("id", "nombre", "rol", "ficha", "secreto", "actitud", "reacciones"):
            assert k in s, f"sospechoso sin '{k}'"
        assert set(s["reacciones"]) <= set(pruebas), f"{s['id']}: reacciona a una prueba que no existe"
    for s in c["sospechosos"]:
        assert set(s.get("pista", {}).get("escena", [])) <= set(pruebas), f"{s['id']}: pista con una prueba que no existe"
    assert any("pista" not in s for s in c["sospechosos"]), "al menos un sospechoso debe conocerse desde el principio"
    if c.get("chispas"):
        # Recorre el caso solo con lo escrito: nada puede depender de que la IA diga una palabra justa.
        marcas = lambda t: [x for m in re.findall(r"\{\{[^|}]*\|([^}]*)\}\}", t) for x in m.split(",")]
        validos = {"x"} | {"p:" + p["id"] for p in c["pericias"]} | {"s:" + s["id"] for s in c["sospechosos"]}
        validos |= {f"m:{i}" for i in range(len(c["solucion"]["motivos"]))}
        textos = [c["intro"]] + [p["texto"] for p in c["escena"] + c["pericias"]]
        destinos = [x for t in textos for x in marcas(t)] + [x for _, abre in c.get("menciones", []) for x in abre]
        assert set(destinos) <= validos, f"chispas que no llevan a nada conocido: {set(destinos) - validos}"
        pruebas = {p["id"] for p in c["escena"]}
        abiertos = {x for t in [c["intro"]] + [p["texto"] for p in c["escena"]] for x in marcas(t)}
        while True:
            hay = [p for p in c["pericias"] if p["id"] not in pruebas and ("p:" + p["id"] in abiertos
                   or ("pista" not in p and set(p.get("requiere", [])) <= pruebas))]
            if not hay:
                break
            for p in hay:
                pruebas.add(p["id"]); abiertos |= set(marcas(p["texto"]))
        faltan = [p["id"] for p in c["pericias"] if p["id"] not in pruebas]
        faltan += [s["id"] for s in c["sospechosos"] if "pista" in s and "s:" + s["id"] not in abiertos]
        if c["dificultad"] != "L":
            faltan += [f"móvil {i}" for i in range(len(c["solucion"]["motivos"])) if f"m:{i}" not in abiertos]
        assert not faltan, f"no se puede llegar sin la IA a: {faltan}"
    sol = c["solucion"]
    assert sol["culpable"] in [s["id"] for s in c["sospechosos"]], "el culpable no es un sospechoso"
    assert 0 <= sol["motivo"] < len(sol["motivos"]), "motivo fuera de rango"
    assert sol["claves"] and set(sol["claves"]) <= set(pruebas), "claves inválidas"
    assert sol["relato"], "falta el relato"
    if "laboratorio" in c:
        f = c["laboratorio"]["factores"]
        assert len(sol["regla"]) == len(f) == len(c["laboratorio"]["conocido"]), "regla y conocido deben tener un valor por factor"
        assert all(-1 <= r < len(x["opciones"]) for r, x in zip(sol["regla"], f)), "regla fuera de rango"


def main():
    indice, ids, errores = [], set(), []
    for ruta in sorted((RAIZ / "fuente").glob("*.py")):
        if ruta.name.startswith("_"):
            continue
        try:
            c = leer(ruta)
            validar(c)
            assert c["id"] not in ids, "id repetido"
        except Exception as e:
            errores.append(f"{ruta.name}: {e}")
            continue
        ids.add(c["id"])
        dato = base64.b64encode(json.dumps(c, ensure_ascii=False).encode()).decode()
        (RAIZ / f"{c['id']}.txt").write_text(dato, encoding="ascii")
        indice.append({"id": c["id"], "titulo": c["titulo"], "tema": c.get("tema", "real"), "dificultad": c["dificultad"], "autor": c.get("autor", "Anónimo")})
    indice.sort(key=lambda x: (DIFICULTADES.index(x["dificultad"]), x["titulo"]))
    (RAIZ / "indice.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(indice)} caso(s) generado(s)")
    for e in errores:
        print("ERROR", e)
    sys.exit(1 if errores else 0)


if __name__ == "__main__":
    main()
