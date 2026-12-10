import pytest
pytest.main(["-v", "test_unitario.py", "test_integracion.py"])

pytest.main(["-v", "-s", "test_funcional.py", "test_rendimiento.py"])

pytest.main(["-v", "test_verificacion.py"])
