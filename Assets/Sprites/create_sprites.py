from PIL import Image, ImageDraw

# 玩家图像
player_img = Image.new('RGB', (64, 64), color='red')
draw = ImageDraw.Draw(player_img)
draw.rectangle([10, 10, 54, 54], fill='white')
player_img.save('player.png')

# 敌人图像
enemy_img = Image.new('RGB', (64, 64), color='blue')
draw = ImageDraw.Draw(enemy_img)
draw.rectangle([10, 10, 54, 54], fill='white')
enemy_img.save('enemy.png')

# 收集品图像
collectible_img = Image.new('RGB', (64, 64), color='yellow')
draw = ImageDraw.Draw(collectible_img)
draw.rectangle([10, 10, 54, 54], fill='white')
collectible_img.save('collectible.png')

# 平台图像
platform_img = Image.new('RGB', (64, 64), color='green')
draw = ImageDraw.Draw(platform_img)
draw.rectangle([10, 10, 54, 54], fill='white')
platform_img.save('platform.png')

# 背景图像
background_img = Image.new('RGB', (1024, 768), color='gray')
draw = ImageDraw.Draw(background_img)
draw.rectangle([10, 10, 1014, 758], fill='white')
background_img.save('background.png')

print("图像素材创建成功！")