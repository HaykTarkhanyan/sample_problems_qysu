uptime; free -g | sed -n 2p; df -h /work | tail -1 | awk '{print $4" disk free"}'
now=$(date +%s); cd /work/jobs
for f in $(ls -t *.state); do read st a b < $f; id=${f%.state}
 l=$(ps -eo args | grep "[b]ench_job.sh $id " | head -1); c=$(echo "$l" | awk '{print $4}'); cmd=$(echo "$l" | cut -d' ' -f6- | grep -oE "layout_check|split_render|render_check|review_copy|[a-z_]+\.py" | head -1)
 case $st in queued) echo "queued  $id cores=$c waits $(( (now-a)/60 )) min  $cmd";; running) echo "running $id cores=$c for $(( (now-a)/60 )) min  $cmd";; esac; done
echo "finished in the last 60 min: $(find . -name '*.state' -mmin -60 | xargs grep -l exit | wc -l)"
