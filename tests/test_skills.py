from talentscope.limpieza.normalizadores import cargar_catalogo_skills, normalizar_skills

CATALOGO = cargar_catalogo_skills()


def test_java_spring_con_barra():
    assert normalizar_skills("java / spring", CATALOGO) == "Java|Spring Boot"


def test_coma_y_repetidos():
    assert normalizar_skills("python, Python 3, springboot", CATALOGO) == "Python|Spring Boot"


def test_separador_del_portal():
    assert normalizar_skills("JAVA|spring-boot", CATALOGO) == "Java|Spring Boot"