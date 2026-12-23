for attempt in range(1, 4):
    ok = attempt = 2
    if not ok:
        print(f"try {attempt}: failed")
        continue
    print(f"try {attempt}: passed")
    break