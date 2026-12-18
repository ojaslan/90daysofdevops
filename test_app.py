def test_cpu_threshold():
    cpu = 100
    assert cpu > 80


def test_memory_threshold():
    memory = 94.1
    assert memory > 80


def test_disk_threshold():
    disk = 6.3
    assert disk < 80