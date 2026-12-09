# HoaxEdu deploy package

Contents for the public `Alfarezi06/hoaxedu` repository:

- `hoaxedu-source.zip` — cleaned Flask project (no `.venv`, local database, or `.env`)
- `build.py` — safely unpacks the source and installs its dependencies
- `render.yaml` and `requirements.txt` — Render Blueprint configuration

On GitHub, upload these files to the repository root and commit them. Then, in Render, choose **New > Blueprint**, connect `Alfarezi06/hoaxedu`, and apply the `hoaxedu` service. Render will provide an `onrender.com` URL when deployment completes.

The public copy disables shared analysis and quiz histories. Render's free service sleeps after 15 idle minutes and can take about a minute to wake on the next visit.
