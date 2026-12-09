# HoaxEdu

HoaxEdu is a Flask site for digital literacy lessons, quizzes, and information analysis.

## Deploy on Render

1. Sign in to Render with GitHub.
2. Choose **New > Blueprint** and connect this repository.
3. Review the `hoaxedu` service from `render.yaml` and choose **Apply**.
4. Render will provide the public `onrender.com` address after the build succeeds.

The public instance does not store or display shared analysis or quiz histories. Render's free service sleeps after 15 minutes without traffic; its next visit can take about a minute to wake.

The app source is kept in `hoaxedu-source.zip`; `build.py` extracts it and installs the app dependencies during deployment.
