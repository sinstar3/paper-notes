function varargout = run_psimvc_pg_fixed(varargin)
% Compatibility entry. Implementation: scripts/pg/run_psimvc_pg_fixed_impl.m
addpath(fullfile(fileparts(mfilename('fullpath')),'pg'));
if nargout
    [varargout{1:nargout}] = run_psimvc_pg_fixed_impl(varargin{:});
else
    run_psimvc_pg_fixed_impl(varargin{:});
end
end
