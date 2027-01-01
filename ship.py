import pygame
from pygame.sprite import Sprite

class Ship(Sprite):
    """管理飞船的类"""

    def __init__(self, ai_game):
        """初始化飞船并设置其初始位置"""
        super().__init__()
        self.screen = ai_game.screen#将屏幕赋给该属性
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()#将屏幕的rect属性赋给该属性

        #加载飞船图像并获取其外接矩形
        #pygame能够把所有游戏元素当作矩形(rect对象)来处理，故而高效
        #pygame.image.load(飞船图像文件的位置)，返回一个表示飞船的surface
        #该surface被赋给image属性
        self.image = pygame.image.load('images/ship.bmp')
        #get_rect()获取相应surface的属性rect(外接矩形)
        self.rect = self.image.get_rect()       

        #每艘飞船都放在屏幕底部中央
        self.rect.midbottom = self.screen_rect.midbottom
        #处理 rect 对象时，可使用矩形的四个角及中心的x坐标、y坐标来指定矩形的位置
        # Pygame中原点(0, 0)位于屏幕的左上角，点向右下方移动时，它的坐标值将增大
        #也可用center、top、bottom、left、right、midbottom、midtop、midleft、midright

        #在飞船的属性x中储存一个浮点数
        #虽然可以使用浮点数来设置 rect 的属性，但 rect 将只保留这个值的整数部分
        #float()函数将 self.rect.x 的值转换为浮点数，并将结果赋给 self.x
        self.x = float(self.rect.x)

        #移动标志，初始不移动
        self.moving_right = False
        self.moving_left = False

    def update(self):
        """根据移动标志调整飞船位置"""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed

        #根据self.x更新rect对象
        self.rect.x = self.x


    def blitme(self):
        """在指定位置绘制飞船"""
        self.screen.blit(self.image, self.rect)

    
    def center_ship(self):
        """将飞船放在屏幕底部的中央"""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)










