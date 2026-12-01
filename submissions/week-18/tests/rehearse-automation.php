<?php
// Additive fictional fixtures only. Does not overwrite earlier milestone evidence.
require __DIR__.'/../../../backend/vendor/autoload.php';
$app=require __DIR__.'/../../../backend/bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();
use Illuminate\Support\Facades\DB;
use App\Services\Automation;
if(!app()->environment('local') || config('automation.transport')!=='simulated') exit('Local simulated environment required.');
$automation=app(Automation::class);
$start=microtime(true);
$run='w18:'.now()->format('YmdHis');
$student=DB::table('users')->where('email','student@example.test')->value('id');
$adviser=DB::table('users')->where('email','adviser@example.test')->value('id');
if(!$student || !$adviser) exit('Controlled users required.');
$ids=[];
foreach(['future'=>now()->addHours(2),'past'=>now()->subHours(2)] as $case=>$when){
 $ids[$case]=DB::table('consultations')->insertGetId(['student_id'=>$student,'adviser_id'=>$adviser,'agenda'=>"CONTROLLED WEEK18 $run $case automation fixture",'scheduled_at'=>$when,'status'=>'confirmed','created_at'=>now(),'updated_at'=>now()]);
}
$ids['action']=DB::table('action_items')->insertGetId(['consultation_id'=>$ids['past'],'description'=>"CONTROLLED WEEK18 $run deadline fixture",'due_at'=>now()->subMinutes(5),'status'=>'open','created_at'=>now(),'updated_at'=>now()]);
$automation->scan(); $before=DB::table('outbox')->count();
$automation->scan(); $after=DB::table('outbox')->count();
$keys=["reminder:{$ids['future']}","missed:{$ids['past']}","deadline:{$ids['action']}",'summary:'.$student.':'.now()->timezone('Asia/Manila')->toDateString()];
foreach(['success','transient','permanent','timeout'] as $mode){
 $key=$run.':'.$mode; $keys[]=$key;
 $automation->enqueue($key,'progress_summary',$student);
 DB::table('outbox')->where('event_key',$key)->update(['simulation'=>$mode]);
}
$steps=[];
do {
 $metrics=$automation->work();
 $rows=DB::table('outbox')->whereIn('event_key',$keys)->get(['id','event_key','kind','status','attempts','available_at','correlation_id','failure_code']);
 $steps[]=['captured_at'=>now()->timezone('Asia/Manila')->toIso8601String(),'elapsed_seconds'=>round(microtime(true)-$start,2),'events'=>$rows,'metrics'=>$metrics];
 $pending=$rows->whereIn('status',['pending','retry'])->count();
 if($pending) sleep(5);
} while($pending && microtime(true)-$start<300);
$eventIds=$rows->pluck('id');
$receipts=DB::table('notification_receipts')->whereIn('outbox_id',$eventIds)->get();
$checks=['scan_idempotent'=>$before===$after,'four_kinds'=>$rows->pluck('kind')->unique()->count()===4,'no_pending'=>$pending===0];
foreach(['success'=>['delivered',1,1],'transient'=>['delivered',2,1],'permanent'=>['manual_review',1,0],'timeout'=>['manual_review',3,0]] as $mode=>$expected){
 $row=$rows->firstWhere('event_key',$run.':'.$mode);
 $checks[$mode]=$row && $row->status===$expected[0] && $row->attempts===$expected[1] && $receipts->where('outbox_id',$row->id)->count()===$expected[2];
}
$record=['run'=>$run,'source'=>'Week18 working tree based on a63da6e; automation source unchanged','started_at_manila'=>\Carbon\Carbon::createFromTimestampUTC($start)->timezone('Asia/Manila')->toIso8601String(),'captured_at_manila'=>now()->timezone('Asia/Manila')->toIso8601String(),'elapsed_seconds'=>round(microtime(true)-$start,2),'predicted'=>['success'=>'delivered, one attempt/receipt','transient'=>'retry then delivered, two attempts/one receipt','permanent'=>'manual review, one attempt/no receipt','timeout'=>'manual review after three attempts/no receipt','duplicate_scan'=>'no extra events'],'clock'=>'real wall clock; past schedule/due timestamps are fictional test conditions, not backdated evidence','steps'=>$steps,'fixture_ids'=>$ids,'final'=>$rows,'receipts'=>$receipts,'audits'=>DB::table('workflow_audits')->whereIn('entity_id',$eventIds)->where('event','like','outbox.%')->get(),'checks'=>$checks,'passed'=>!in_array(false,$checks,true)];
file_put_contents(__DIR__.'/automation-results.json',json_encode($record,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES));
echo json_encode(['run'=>$run,'elapsed_seconds'=>$record['elapsed_seconds'],'checks'=>$checks,'passed'=>$record['passed']]).PHP_EOL;
exit($record['passed']?0:1);
