class Settings:
    """Game settings"""
    # تنظیمات اصلی بازی

    def __init__(self):
        # تنظیمات عرض و ارتفاع صفحه بازی
        self.screen_width = 800
        self.screen_height = 600
        # پس زمینه
        self.bg_color = (25, 25, 40)
        # سرعت حرکت افقی سفینه
        self.ship_speed = 4
        # سرعت حرکت عمودی گلوله
        self.bullet_speed = 8
        # عرض و ارتفاع گلوله
        self.bullet_width = 4
        self.bullet_height = 12
        # رنگ گلوله
        self.bullet_color = (255, 80, 80)
        # سرعت سقوط دشمن
        self.target_speed = 1
        # عرض و ارتفاع دشمن
        self.target_width = 40
        self.target_height = 30
        # رنگ سبز دشمن ها
        self.target_color = (80, 255, 120)
