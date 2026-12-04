# make build      cross-build source/ on the Mac (source/build/us_pc)
# make stage      add the model and HD texture packs (build/stage)
# make install    copy it to the Pi (settings: tools/install.sh)
build:
	tools/build.py

stage:
	tools/stage.py

install:
	tools/install.sh

.PHONY: build stage install
