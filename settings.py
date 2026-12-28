class Settings:
    """储存游戏《外星人入侵》中所有设置的类"""

    def __init__(self):
        """初始化游戏设置"""
        #屏幕设置
        self.screen_width = 1200
        self.screen_height = 800
        #设置背景色，pygame默认创建黑色屏幕
        self.bg_color = (230, 230, 230)#浅灰色

        #飞船的设置
        self.ship_speed = 1.5

        #子弹设置，可在试运行时自行调整
        self.bullet_speed = 2.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullett_color = (60, 60, 60)
        self.bullets_allowed = 3







