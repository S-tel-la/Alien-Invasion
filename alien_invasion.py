#由于pygame现在只支持python3.12以下的版本(详见https://github.com/pygame/pygame/pull/4885)
#故决定使用社区版本pygame(package_name: pygame-ce)，实际用法与pygame一致

import sys  #实现退出游戏功能

import pygame   #包含开发游戏功能

from settings import Settings
from ship import Ship

class AlienInvasion:
    """管理游戏资源和行为的类"""

    def __init__(self):
        """初始化游戏并创建游戏资源"""
        pygame.init()#初始化背景
        self.clock = pygame.time.Clock()
        #建立初始化时钟，在主循环每次运行通过后进行计时
        #理想情况下，游戏在所有系统中都应该以相同的速度(帧率)运行
        #用于与帧率同步，若循环速度超过定义的帧率，将暂停循环，等待游戏运行速度恢复一致
        #确保程序运行与屏幕刷新的速度一致
        self.settings = Settings()

        #创建显示窗口，size参数接受元组。self.screen被赋予surface对象
        #surface是屏幕的一部分，用于显示游戏元素。每个元素都是一个surface
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width,self.settings.screen_height)
                                            )
        #设置窗口名称
        pygame.display.set_caption("Alien Invasion")
        #调用Ship()时，必须提供一个参数：一个AlienInvasion实例
        #此处self指向的是当前AlienInvasion实例
        self.ship = Ship(self)
        
    def run_game(self):
        """开始游戏的主循环"""
        while True:
            #要调用当前类的方法，可使用点号，并指定变量名 self 和要调用的方法的名称
            self._check_events()
            #更新飞船位置
            self.ship.update()
            #更新屏幕图像
            self._update_screen()
            self.clock.tick(60)
            #tick()接受一个参数：游戏的帧率，python会让这一循环每秒恰好运行帧率次数
            #若发现游戏运行速度的一致性变差，尝试不同帧率

    def _check_events(self):
        """响应键鼠事件"""
        #监听键盘与鼠标事件
        for event in pygame.event.get():
        #pygame.event.get()访问Pygame检测到的事件列表
        #包含在上次调用后发生的所有事件。所有键鼠事件都将导致for循环运行
            if event.type == pygame.QUIT:
            #当玩家单击游戏窗口的关闭按钮时，将检测到pygame.QUIT事件
                #退出游戏
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
    
    def _check_keydown_events(self, event):
        """响应按下"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_q:
            #需确保输入法为英文
            sys.exit()


    def _check_keyup_events(self, event):
        """响应释放"""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False


    def _update_screen(self):
        """更新屏幕上的图像，并切换到新屏幕"""
        #每次循环都重新绘制屏幕，fill()用背景色填充窗口,只接受一个表示颜色的实参
        self.screen.fill(self.settings.bg_color)
        #每次循环都重新绘制飞船
        self.ship.blitme()

        #让最近绘制的屏幕可见，管理屏幕更新
        pygame.display.flip()


if __name__ == '__main__':
    #只有直接运行此文件而非被import导入时，才执行
    #Python每个模块都有一个内置变量__name__，直接运行这个文件时变量为__main__
    #被import导入时，变量的值为模块名
    #防止意外启动游戏
    ai = AlienInvasion()#创建实例
    ai.run_game()#开始游戏











