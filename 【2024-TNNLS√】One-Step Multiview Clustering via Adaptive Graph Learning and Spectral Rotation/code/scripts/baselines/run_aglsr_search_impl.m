function run_aglsr_search_impl(out,stage)
root=fileparts(fileparts(fileparts(mfilename('fullpath'))));
maxNumCompThreads(1);ps=parallel.Settings;ps.Pool.AutoCreate=false;
addpath(genpath(fullfile(root,'third_party','AGLSR')));
addpath(fullfile(out,'adapters'),'-begin');
inputs=load(fullfile(out,'inputs.mat'));grid=load(fullfile(out,'grid.mat'));
n=size(inputs.cases{1}.available,1);k=double(inputs.num_clusters);
dummy=mod((1:n)'-1,k)+1;
iteration_cap=200;
% 恢复 OAGL 公开 main.m 中的掩码生成，保持随机函数调用顺序。
rand('state',1);author_mask=false(n,5);
for v=1:5,pos=randperm(n);author_mask(pos(1:floor(n*.5)),v)=true;end
save(fullfile(out,'oagl_mask.mat'),'author_mask');
rng('default');
if strcmp(stage,'complete_extended')
    selected=load(fullfile(out,'extended_ids.mat'));config_ids=double(selected.config_ids(:))';case_ids=0;policies={'complete'};stage='complete';
elseif strcmp(stage,'complete')
    config_ids=1:numel(grid.configs);case_ids=0;policies={'complete'};
elseif strcmp(stage,'missing_grid_extended')
    config_ids=113:numel(grid.configs);case_ids=[1,3,5,7];policies={'zero_features','observed_graph'};iteration_cap=10;stage='missing_grid';
elseif strcmp(stage,'missing_grid')
    config_ids=1:112;case_ids=[1,3,5,7];policies={'zero_features','observed_graph'};iteration_cap=10;
elseif strcmp(stage,'missing')
    config_ids=1:numel(grid.configs);case_ids=[1,3,5,7];policies={'zero_features','observed_graph'};
elseif strcmp(stage,'validation')
    selected=load(fullfile(out,'missing_grid_best.mat'));config_ids=double(selected.config_ids(:))';
    selected_pairs=load(fullfile(out,'missing_grid_best_pairs.mat'));
    case_ids=[1,3,5,7,8:23];policies={'zero_features','observed_graph'};
else,error('Unknown stage');end
for config_id=config_ids
    config=grid.configs{config_id};
    if strcmp(stage,'validation')
        policies={};
        for pair_id=1:numel(selected_pairs.pairs)
            pair=selected_pairs.pairs{pair_id};
            if double(pair.config_id)==config_id,policies{end+1}=pair.policy;end
        end
    end
    for policy_id=1:numel(policies)
        policy=policies{policy_id};
        for case_id=case_ids
            target=fullfile(out,sprintf('%s_g%03d_p%d_c%02d.mat',stage,config_id,policy_id,case_id));
            if exist(target,'file'),continue;end
            order=1:n;
            if case_id==0,available=true(n,5);
            elseif case_id<=6
                available=logical(inputs.cases{case_id}.available);order=double(inputs.cases{case_id}.order);
            elseif case_id==7,available=author_mask;
            elseif case_id<=11
                if case_id==11,available=author_mask;else,available=logical(inputs.cases{2*(case_id-8)+1}.available);end
                rng(2000+case_id);order=randperm(n);available=available(order,:);
            else
                % 参数确定后新生成种子100..109，不用于选择配置。
                rng(100+case_id-12);available=rand(n,5)>=.5;
                ids=find(~any(available,2));
                for idx=ids',available(idx,randi(5))=true;end
                if case_id>=22
                    rng(3000+case_id);order=randperm(n);available=true(n,5);
                end
            end
            X=inputs.raw_views';
            for v=1:numel(X)
                X{v}=X{v}(:,order);
                if strcmp(config.normalization,'matched_l2')
                    X{v}=X{v}./(sqrt(sum(X{v}.^2,1))+1e-9);
                end
                X{v}(:,~available(:,v))=0;
            end
            rng(0);status='ok';message='';prediction=[];curve=[];started=tic;
            try
                [~,prediction,curve]=AGLSR_compat(X,strcmp(config.normalization,'author'),double(config.knn),dummy,iteration_cap,[1,double(config.lambda2),double(config.lambda3)],available,strcmp(policy,'observed_graph'));
                if any(~isfinite(prediction))||any(~isfinite(curve)),error('Nonfinite output');end
            catch err,status='failed';message=getReport(err,'extended','hyperlinks','off');end
            seconds=toc(started);
            save(target,'config_id','case_id','policy','order','available','prediction','curve','status','message','seconds','iteration_cap');
        end
    end
    fprintf('%s config=%d/%d finished\n',stage,config_id,numel(grid.configs));
end
end
