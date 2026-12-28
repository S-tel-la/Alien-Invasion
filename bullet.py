import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
#子图形Spride可将游戏中的元素（子图形）编组，故而可以同时操作编组中所有元素
#避免了编码者一个个调整触发事件
    """管理飞船所发射的子弹的类"""

    def __init__(self, ai_game):
        """在飞船当前位置创建一个子弹对象"""
        super().__init__()#需要当前AlienInvasion实例，调用super()来继承Sprite
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.color = self.settings.bullett_color

        #先在原点创建表示子弹的矩形，再设置正确位置
        #子弹不基于图像文件，必须使用pygame.Rect()类从头开始创建矩形
        self.rect = pygame.Rect(0, 0, self.settings.bullet_width, 
                    self.settings.bullet_height)
        #将子弹的前中央对准飞船的前中央，让子弹出现在飞船顶部
        self.rect.midtop = ai_game.ship.rect.midtop

        #使用浮点数表示子弹位置
        self.y = float(self.rect.y)

    def update(self):
        """向上移动子弹"""
        #更新子弹的位置
        self.y -= self.settings.bullet_speed
        #更新子弹rect的位置
        self.rect.y = self.y

    def draw_bullet(self):
        """在屏幕上绘制子弹"""
        pygame.draw.rect(self.screen, self.color, self.rect)







