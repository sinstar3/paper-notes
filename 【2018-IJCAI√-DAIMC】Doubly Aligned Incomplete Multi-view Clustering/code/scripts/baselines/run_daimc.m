function run_daimc(out)
root=fileparts(fileparts(fileparts(mfilename('fullpath'))));src=fullfile(root,'third_party','DAIMC');addpath(genpath(src));maxNumCompThreads(1);
for f=1:numel(dir(fullfile(out,'inputs','case_*.mat')))
 files=dir(fullfile(out,'inputs','case_*.mat'));item=load(fullfile(files(f).folder,files(f).name));id=sscanf(files(f).name,'case_%d.mat');target=fullfile(out,sprintf('result_DAIMC_case_%d.mat',id));if exist(target,'file'),continue,end
 raw=item.raw_views';av=logical(item.available);order=item.order;c=double(item.num_clusters);v=numel(raw);rng(6821,'twister');X=cell(v,1);W=cell(v,1);
 for q=1:v,xx=raw{q};ids=find(av(:,q));xx(:,ids)=xx(:,ids)./(sqrt(sum(xx(:,ids).^2,1))+1e-9);xx(:,~av(:,q))=0;X{q}=xx;W{q}=diag(double(av(:,q)));end
 status='ok';message='';embedding=[];iterations=NaN;started=tic;try,[U,V,B]=newinit(X,W,c,v);[~,V,~,F]=DAIMC(X,W,U,V,B,zeros(size(av,1),1),c,v,struct('afa',1e-4,'beta',10000));embedding=V;iterations=numel(F);catch err,status='failed';message=getReport(err,'extended','hyperlinks','off');end;seconds=toc(started);save(target,'status','message','embedding','iterations','seconds','order');fprintf('DAIMC %d %s %.2f\n',id,status,seconds);
end
rmpath(genpath(src));
end

