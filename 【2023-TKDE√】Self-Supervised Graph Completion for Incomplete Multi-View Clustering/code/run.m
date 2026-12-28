function run(dataset)
%RUN Launch the SGC-IMVC author code kept under code/third_party/sgc_imvc.
%   run() uses the BBCSport demo.  Pass "3sources" or "caltech7" to
%   select another bundled author demo.

model_dir = fileparts(mfilename('fullpath'));
code_dir = fullfile(model_dir, 'code');
author_dir = fullfile(code_dir, 'third_party', 'sgc_imvc');
addpath(genpath(author_dir));

if nargin == 0
    dataset = "bbc";
end

old_dir = pwd;
cleanup = onCleanup(@() cd(old_dir));
cd(author_dir);

switch lower(string(dataset))
    case "bbc"
        Demo_bbc;
    case "3sources"
        Demo_3sources;
    case "caltech7"
        Demo_Caltech7;
    otherwise
        error('Unknown dataset "%s". Use bbc, 3sources, or caltech7.', dataset);
end
end
