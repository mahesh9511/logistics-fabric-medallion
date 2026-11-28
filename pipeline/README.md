# Pipeline `file_data_master_pl`

Three Notebook activities, each succeeding before the next starts: **Load_Bronze -> Bronze_To_Silver -> Silver_To_Gold**.
Every activity passes `masterPipelineRunID = @pipeline().RunId` into the notebook parameter cell, so the same run ID lands in `Added_By` in all three layers. Retry: 2 x 120 s (added after HTTP 430 `TooManyRequestsForCapacity` on the trial capacity).

`file_data_master_pl.json` has workspace and notebook IDs replaced by `<placeholders>`. It is a structural reference, not a one-click import: to rebuild, create the pipeline in Fabric and select your own notebooks in each activity. If you export your own pipeline JSON, replace every GUID with a placeholder before committing.
