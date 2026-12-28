function run()
%RUN Launch the PIC author code kept under code/third_party/pic.

model_dir = fileparts(mfilename('fullpath'));
code_dir = fullfile(model_dir, 'code');
author_dir = fullfile(code_dir, 'third_party', 'pic');
addpath(genpath(author_dir));

old_dir = pwd;
cleanup = onCleanup(@() cd(old_dir));
cd(author_dir);
main_pic;
end
