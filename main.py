def preprocess_feature(value):
    """Giả lập xử lý 1 feature trong bộ 1000+ features của bạn"""
    if value is None:
        return 0
    return value * 2

if __name__ == "__main__":
    print(f"Result: {preprocess_feature(10)}")
