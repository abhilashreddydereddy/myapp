from ansible.module_utils.basic import AnsibleModule
def run_module():
	module_args=dict(
		name=dict(type='str', require=True)
	)
	module=AnsibleModule(argument_spec=module_args)
	
	result=dict(
		changed=False,
		message='Hello',
		original_message=module.params['name']
	)
	
	module.exit_json(**result)

def main():
	run_module()
	
if __name__ == "__main__":
	main()
