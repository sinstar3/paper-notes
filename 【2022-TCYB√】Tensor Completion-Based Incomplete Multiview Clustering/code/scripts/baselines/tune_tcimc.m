function tune_tcimc(base,out)
% 18 组覆盖式开发集搜索；仅 case_1 参与选择。
grid=[.10 .30 1.10 0    7; .10 .60 1.30 .01 9; .10 .90 1.60 .10 12; ...
      .30 .30 1.30 .10 9; .30 .60 1.60 0   12; .30 .90 1.10 .01 7; ...
      .80 .30 1.60 .01 12;.80 .60 1.10 .10 7; .80 .90 1.30 0    9; ...
      .03 .60 1.30 .10 7; .03 .90 1.60 0    9; .03 .30 1.10 .01 12; ...
      .50 .90 1.10 .10 9; .50 .30 1.30 0   12; .50 .60 1.60 .01 7; ...
      1.20 .60 1.10 0    9; 1.20 .90 1.30 .01 12;1.20 .30 1.60 .10 7];
if ~exist(out,'dir'),mkdir(out);end
for i=1:size(grid,1)
 d=fullfile(out,sprintf('candidate_%02d',i)); if ~exist(d,'dir'),mkdir(d);end
 if ~exist(fullfile(d,'inputs'),'dir'),mkdir(fullfile(d,'inputs'));copyfile(fullfile(base,'inputs','case_1.mat'),fullfile(d,'inputs','case_1.mat'));end
 p=struct('b',grid(i,1),'p',grid(i,2),'r',grid(i,3),'lambda',grid(i,4),'k',grid(i,5),'only_tc',true);
 save(fullfile(d,'parameters.mat'),'p');run_imvtsc_tcimc(d,p,1);
end
save(fullfile(out,'grid.mat'),'grid');
end
