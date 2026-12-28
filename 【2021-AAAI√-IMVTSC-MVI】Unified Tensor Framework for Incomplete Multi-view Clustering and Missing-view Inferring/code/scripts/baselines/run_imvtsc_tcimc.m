function run_imvtsc_tcimc(out, tc_params, case_ids, only_method)
root=fileparts(fileparts(fileparts(mfilename('fullpath')))); maxNumCompThreads(1);
if nargin<2,tc_params=struct('b',.3,'p',.6,'r',1.3,'lambda',0,'k',9);end
if nargin<3,case_ids=[];end
if nargin<4,only_method='IMVTSC';end
ims=fullfile(root,'third_party','IMVTSC_MVI_author','AAAI21-IMVTSC-MVI-main');
tcs=fullfile(root,'third_party','TCIMC_author','2022-IEEE-TCYB-TCIMC-main');
files=dir(fullfile(out,'inputs','case_*.mat'));
for f=1:numel(files)
 item=load(fullfile(files(f).folder,files(f).name)); id=sscanf(files(f).name,'case_%d.mat'); if ~isempty(case_ids)&&~ismember(id,case_ids),continue,end; raw=item.raw_views'; av=logical(item.available); order=item.order; c=double(item.num_clusters); n=size(av,1); v=numel(raw);
 for method={only_method}
  name=method{1}; target=fullfile(out,sprintf('result_%s_case_%d.mat',name,id)); if exist(target,'file'),continue,end
  if isfield(tc_params,'only_tc') && tc_params.only_tc && strcmp(name,'IMVTSC'), continue; end
  addpath(genpath(ternary(strcmp(name,'IMVTSC'),ims,tcs))); started=tic; status='ok'; message=''; embedding=[]; affinity=[]; iterations=0;
  try
   if strcmp(name,'IMVTSC')
    X=cell(v,1); W=cell(v,1); Z0=cell(v,1); Ne=zeros(v,1);
    for q=1:v
     ids=find(av(:,q)); miss=find(~av(:,q)); xx=raw{q}; xx(:,ids)=xx(:,ids)./(sqrt(sum(xx(:,ids).^2,1))+1e-9); X{q}=xx; X{q}(:,miss)=0;
     W{q}=eye(n);W{q}(:,ids)=[];Ne(q)=numel(miss); opts=struct('NeighborMode','KNN','WeightMode','Binary','k',11); g=full(constructW(xx(:,ids)',opts)); H=diag(av(:,q));H(:,miss)=[];Z0{q}=H*max(g,g')*H';
    end
    [Z,~,~,obj]=IMVTSC(Z0,X,Ne,W,1e-5,.01,.01,1e-2,1.2,120); iterations=numel(obj); affinity=zeros(n);for q=1:v,affinity=affinity+Z{q};end;affinity=(affinity/v+affinity'/v)/2;
   else
    S=cell(v,1);G=cell(v,1);omega=zeros(n,n,v);
    for q=1:v
     ids=find(av(:,q)); xx=raw{q}(:,ids); xx=xx./(sqrt(sum(xx.^2,1))+1e-9); g=tc_graph(xx,tc_params.k); G{q}=zeros(numel(ids),n);G{q}(sub2ind(size(G{q}),(1:numel(ids))',ids))=1;S{q}=g; if ~isequal(size(g),[numel(ids),numel(ids)]), error('TCIMC 图尺寸错误：%d x %d，期待 %d x %d',size(g,1),size(g,2),numel(ids),numel(ids)); end; omega(:,:,q)=G{q}'*ones(numel(ids))*G{q};
    end
    [~,affinity,iterations]=tc_core(S,G,c,omega,tc_params.b,tc_params.p,tc_params.r,tc_params.lambda); affinity=(affinity+affinity')/2;
   end
   [embedding,~]=eig1(diag(sum(affinity))-affinity,c,0); embedding=embedding./max(sqrt(sum(embedding.^2,2)),1e-12);
  catch err,status='failed';message=getReport(err,'extended','hyperlinks','off');end
  seconds=toc(started);save(target,'status','message','embedding','affinity','iterations','order','seconds','name');rmpath(genpath(ternary(strcmp(name,'IMVTSC'),ims,tcs)));fprintf('%s %d %s %.2f\n',name,id,status,seconds);
 end
end
end
function [F,W,iterations]=tc_core(S,G,c,omega,b,p,r,lambda)
n=size(G{1},2); nv=numel(S); S3=zeros(n,n,nv);Q2=cell(nv,1);P=Q2;E=Q2;for j=1:nv,S3(:,:,j)=G{j}'*S{j}*G{j};Q2{j}=zeros(size(S{j}));P{j}=Q2{j};E{j}=P{j};end
mu=1e-4;Q1=zeros(size(S3));Q3=Q1;Y=Q1;Z=S3;M=Q1;W=Q1;F=zeros(n,c);alpha=ones(1,nv)/nv;beta=ones(n,1);
for it=1:100
 Xk=Z;Mk=M;for j=1:nv,P{j}=S{j}+Q2{j}/mu-E{j};Z(:,:,j)=.5*(M(:,:,j)-Q1(:,:,j)/mu+W(:,:,j)-Q3(:,:,j)/mu)-Y(:,:,j).*omega(:,:,j)/mu;d=Z(:,:,j)+Q3(:,:,j)/mu-alpha(j)^r*b*L2_distance_1(F',F')/mu;d=d-diag(diag(d));for ii=1:n,W(ii,:,j)=EProjSimplex_new(d(ii,:));end,end
 [M,~,~]=prox_tnn(Z+Q1/mu,beta/mu,p,2);tw=zeros(n);for j=1:nv,tw=tw+alpha(j)^r*W(:,:,j);end;tw=(tw+tw')/2;[F,~,~]=eig1(diag(sum(tw))-tw,c,0);for j=1:nv,temp=S{j}-P{j}+Q2{j}/mu;E{j}=max(0,temp-lambda/mu)+min(0,temp+lambda/mu);h(j)=trace(F'*W(:,:,j)*F);end;t=(r*h).^(1/(1-r));if sum(t)>0,alpha=t/sum(t);end
 ch=max([max(abs(Z(:)-Xk(:))),max(abs(M(:)-Mk(:))),max(abs(Z(:)-M(:)))]);for j=1:nv,tP(:,:,j)=G{j}'*P{j}*G{j};end;Q1=Q1+mu*(Z-M);for j=1:nv,Q2{j}=Q2{j}+mu*(S{j}-P{j}-E{j});end;Q3=Q3+mu*(Z-W);Y=Y+mu*(Z-tP).*omega;mu=mu*1.1;if ch<1e-8,break,end
end
iterations=it; W=tw;
end
function x=ternary(c,a,b),if c,x=a;else,x=b;end,end
function S=tc_graph(X,k)
% graph_construction.m 的单视图等价实现，使 k 成为显式可调参数。
D=L2_distance_1(X,X);[ds,ix]=sort(D,2);n=size(X,2);S=zeros(n);
for j=1:n, di=ds(j,2:k+2); id=ix(j,2:k+2); S(j,id)=(di(k+1)-di)/(k*di(k+1)-sum(di(1:k))+eps);end
S=(S+S')*.5;
end
