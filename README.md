# DeadByDaylightStats
As of writing, contains screenshots of all survivors in the main menu with a ruler on top, measuring the respective survivor's height in pixels as well as a python script that generates a chart from said screenshot files

![chart](https://raw.githubusercontent.com/ItsCubeTime/DeadByDaylightStats/refs/heads/main/heightChart.png)

You can also view the html version allowing in-browesr text search at https://htmlpreview.github.io/?https://raw.githubusercontent.com/ItsCubeTime/DeadByDaylightStats/refs/heads/main/heightChart.html

# Updates are welcome (when this gets outdated)!

## Step-by-step guide to update the chart

### Taking the screenshots

Ensure your monitor is running in 1080p with the game in fullscreen, borderless.

When taking new screenshots, rightclick the [ruler](https://github.com/andrijac/ruler) and enable vertical, then place the bottom of the ruler against the top of the play button & the top of the ruler against the top of the character (including accessories/hats). Some inprecision is to be expected as the character moves around a bit, but try to adjust the top part of the ruler to the highest point when the character is not leaning *all too much*.

If the camera or survivor position of the start menu screen changes in the future, all screenshots would have to be retaken so they compare well to each other.

### Generating the chart
Once you've taken the screenshots, put them inside a subdirectory `screenshots` named something like `Dwight Example Name 123px`, make sure you have python from https://python.org installed & run the `.py` file. Then open the generated `heightChart.html` file, take a screenshot of the produced chart & save it next to the `.py` file renamed to `heightChart.png`.

### How to submit your updates
1. Create an account here on github
2. Go to https://github.com/ItsCubeTime/DeadByDaylightStats/fork > > Click on `Create  fork`
3. Click on the big `+` button next to the green one > Click on `Upload Files` > Drag & drop your additions or changes. For screenshots, you need to drag an entire folder named `screenshots` containing your added files. Before doing this however, remove files from your local `screenshots` folder that are not already present remotely.
4. Go to https://github.com/ItsCubeTime/DeadByDaylightStats/pulls > Click on `New Pull Request` > Click on the rightmost text saying `compare: main` and select the other option in your dropdown > Create pull request.
   
