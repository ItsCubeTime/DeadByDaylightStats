import pathlib,datetime

class Character():
    def __init__(self,name:str,heightInPx:int):
        self.name=name;self.heightInPx=heightInPx
    def __lt__(a,b):return a.heightInPx<b.heightInPx
characters:list[Character]=[]
title="Main menu pixel height of all survivors"
description="Measured using on screen ruler from https://github.com/andrijac/ruler with the program running in 1080p on "+datetime.datetime.now().strftime("%m/%d/%Y")+" (MM/DD/YYYY) Win11. You can find screenshots showing each character height, the generator that produced this image & more on github.com/ItsCubeTime/DeadByDaylightStats"
statTableStr='<style>#descriptor1,#descriptor2{overflow-wrap: break-word;position:absolute;}body{padding:0;margin:0;}*{color:white;}.description{color:gray;}.el{padding-inline:2px;border-bottom-width:1px;border-right-width: 1px;}div{border-style:solid;border-color:white;border-width:0;}</style><div style="padding:0;margin:0;background-image:url(https://i.imgur.com/6QGFqt6.jpeg);padding:30px;width:fit-content;"><div style="box-shadow: 0 0 15px 15px rgba(0, 0, 0, 0.9), inset 0 0 135px 135px rgba(255, 0, 0, 0.04);background-color:rgba(0, 0, 0, 0.9);position:relative;"><div id="descriptor1"><h>'+title+'</h></div><div id="gridOffset"></div><div style="border-top-width: 1px;border-left-width: 1px;max-height:360px;width:fit-content;display:flex;flex-direction:column;flex-wrap:wrap;">'
for file in (pathlib.Path(__file__).parent/'screenshots').glob('*'):
    try:
        if file.is_file() and file.name.endswith('px.jpg'):
            name,heightInPx=file.name[:-6].rsplit(' ',1)
            heightInPx=int(heightInPx)+37 # the ruler I placed werent quite at the bottom, so Im adding a few extra pixels by guesstimating where the characters root bone is placed in screenspace by placing a second ruler right between Steve Harringtons heels and measuring the vertical distance between that point and the bottom of where I placed the ruler, this I measured to 37px
            characters.append(Character(name,heightInPx))
    except Exception as e: print(f"Exception '{e}' raised while parsing file '{file.name}'"); raise e
characters.sort()
for c in characters:statTableStr+=f'<div style="display:flex;"><div class="el" style="width:200px;">{c.name}</div><div class="el" style="flex-grow: 100;text-align: center;">{c.heightInPx}px</div></div>'
statTableStr+='</div><div id="descriptor2" class="description" style="margin-top:10px;">'+description+'</div><div id="bottomOffset"</div></div></div><script>gridOffset.style.height=descriptor1.getBoundingClientRect().height+10+`px`;bottomOffset.style.height=descriptor2.getBoundingClientRect().height+15+`px`;</script>'
print(statTableStr)
(pathlib.Path(__file__).parent/'heightChart.html').open('w+').write(statTableStr)
