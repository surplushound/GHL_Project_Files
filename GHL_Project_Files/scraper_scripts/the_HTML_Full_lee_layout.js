<body>
<div id="confirmModal" name="confirmModal" class="modal hide"></div>
<div class="loading">
<div class="loading-bar">
<img id="loading-spinner" src="includes/images/global/loading-spinner.png"><br>
<span class="loading-title">Request Processing</span>
</div>
</div>
<div id="container" style="display:none;">
<div id="basic-template">
<a class="ui-notify-cross ui-notify-close" href="#">x</a>
<h1>#{title}</h1>
<p>#{text}</p>
</div>
</div>
<div class="navbar navbar-fixed-top">
<div id="siteHeader" class="public">
<div class="container" id="publicHeader">
<div id="publicHeaderCounty" class="pull-left">
<div class="line1"><strong>Lee</strong></div>
<div class="line2"><strong>Clerk of the Courts</strong></div>
<div class="line3">Kevin C. Karnes, Clerk of the Circuit Court &amp; Comptroller</div>
</div>
<div id="publicHeaderInfo" class="pull-right">
<div class="line1"><img src="includes/images/global/realtdm-logo-publicHeader.png" style="margin-top:-6px; margin-right:4px;">REAL<strong>TDM</strong></div>
<div class="line2"><strong>Tax Deed Search</strong></div>
<div class="line3">Public Record</div>
</div>
</div>
</div>
</div>
<div class="site-content public">
<div id="filterErrorModal" class="modal hide" tabindex="-1" role="dialog" aria-labelledby="filterErrorModalLabel" aria-hidden="true">
<div class="modal-header">
<div id="filterErrorModalLabel">No Search Filters Entered</div>
</div>
<div class="modal-body">
<div class="padding10">
<strong><i class="icon icon-info-sign"></i> Search Not Possible!</strong>
<div>Before you can process your search you must supply at least one search filter from the form below.</div>
</div>
</div>
<div class="modal-footer">
<button class="btn btn-primary" data-dismiss="modal" aria-hidden="true">Okay</button>
</div>
</div>
<div class="btn-group" id="caseFiltersStatus">
<ul class="top-menu dropdown-menu">
<li class="dropdown-submenu">
<a href="javascript:void(0)" class="filter-status-sub status-parent selected" id="caseStatus2" tabindex="-1" data-statusid="2">
<i class="icon-ok-sign"></i>
<strong>Active</strong>
</a>
<ul class="dropdown-menu">
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="144" data-parentid="2">
<i class="icon-ok-sign"></i>
Active
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="733" data-parentid="2">
<i class="icon-ok-sign"></i>
Completed - Interpleader
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="734" data-parentid="2">
<i class="icon-ok-sign"></i>
Completed - Interpleader
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="150" data-parentid="2">
<i class="icon-ok-sign"></i>
Active - Sold
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="152" data-parentid="2">
<i class="icon-ok-sign"></i>
Active - Sold Bidder
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="151" data-parentid="2">
<i class="icon-ok-sign"></i>
Active - Sold Applicant
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="146" data-parentid="2">
<i class="icon-ok-sign"></i>
Active - Bidder Defaulted
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="145" data-parentid="2">
<i class="icon-ok-sign"></i>
Active - Applicant Defaulted
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="148" data-parentid="2">
<i class="icon-ok-sign"></i>
Active - Redemption
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="444" data-parentid="2">
<i class="icon-ok-sign"></i>
Active - Resale Full (4 Adv)
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub selected" data-statusid="443" data-parentid="2">
<i class="icon-ok-sign"></i>
Active - Resale 30Day (1 Adv)
</a>
</li>
</ul>
</li>
<li class="">
<a href="javascript:void(0)" class="filter-status-nosub status-parent " id="caseStatus445" tabindex="-1" data-statusid="445">
<i class="icon-ok-sign"></i>
<strong>Canceled - Reschedule</strong>
</a>
</li>
<li class="dropdown-submenu">
<a href="javascript:void(0)" class="filter-status-sub status-parent " id="caseStatus15" tabindex="-1" data-statusid="15">
<i class="icon-ok-sign"></i>
<strong>On Hold</strong>
</a>
<ul class="dropdown-menu">
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="163" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold - Bankruptcy
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="735" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold - Void Sale
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="166" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold - Notice
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="161" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold - Admin
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="162" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold - ADP Required
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="165" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold - Litigation
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="160" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="168" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold - Redemption Short
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="169" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold - W9 Needed
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="167" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold - Payoff
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="1783" data-parentid="15">
<i class="icon-ok-sign"></i>
On Hold - New PIR
</a>
</li>
</ul>
</li>
<li class="dropdown-submenu">
<a href="javascript:void(0)" class="filter-status-sub status-parent " id="caseStatus16" tabindex="-1" data-statusid="16">
<i class="icon-ok-sign"></i>
<strong>List Of Lands</strong>
</a>
<ul class="dropdown-menu">
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="901" data-parentid="16">
<i class="icon-ok-sign"></i>
List of Lands - BOCC Hold
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="902" data-parentid="16">
<i class="icon-ok-sign"></i>
List of Lands - BOCC Purchase
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="905" data-parentid="16">
<i class="icon-ok-sign"></i>
List of Lands - Available For Public
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="906" data-parentid="16">
<i class="icon-ok-sign"></i>
List of Lands - Public Purchase
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="903" data-parentid="16">
<i class="icon-ok-sign"></i>
List of Lands - Escheatment
</a>
</li>
</ul>
</li>
<li class="dropdown-submenu">
<a href="javascript:void(0)" class="filter-status-sub status-parent " id="caseStatus13" tabindex="-1" data-statusid="13">
<i class="icon-ok-sign"></i>
<strong>Completed</strong>
</a>
<ul class="dropdown-menu">
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="153" data-parentid="13">
<i class="icon-ok-sign"></i>
Completed
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="156" data-parentid="13">
<i class="icon-ok-sign"></i>
Completed - Redeemed
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="155" data-parentid="13">
<i class="icon-ok-sign"></i>
Completed - Purchased
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="1109" data-parentid="13">
<i class="icon-ok-sign"></i>
Completed - Cancelled
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="157" data-parentid="13">
<i class="icon-ok-sign"></i>
Completed - Sold Applicant
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="158" data-parentid="13">
<i class="icon-ok-sign"></i>
Completed - Sold Bidder
</a>
</li>
<li>
<a href="javascript:void(0)" class="filter-status-nosub status-sub " data-statusid="856" data-parentid="13">
<i class="icon-ok-sign"></i>
Completed - Escheatment
</a>
</li>
</ul>
</li>
</ul>
</div>
<div class="container content-padding">
<div class="table-div box-shadow">
<div class="header-bar">
<div class="pull-right">
<button class="btn btn-small btn-toggle-box" data-container="publicCaseFilters"><span id="caseFiltersIcon" class="icon icon-chevron-down"></span></button>
</div>
Cases Filters
</div>
<div id="caseFilters">
<div class="toggle-container" id="publicCaseFilters" style="height:0px;">
<form name="casefilterform" id="caseFiltersForm" method="post" action="public/cases/list">
<input type="hidden" name="filterPageNumber" id="filterPageNumber" value="1">
<input type="hidden" name="filterCasesPerPage" id="filterCasesPerPage" value="20">
<input type="hidden" name="filterFiltered" id="filterFiltered" value="1">
<input type="hidden" name="sectionRouteCode" id="sectionRouteCode" value="">
<input type="hidden" name="isPublic" id="isPublic" value="1">
<div class="filter-row toggle-container-content">
<table class="table no-borders filter-table">
<tbody><tr>
<td>
<i class="icon icon-tags"></i> <strong>Case Status</strong>
<div class="muted text-small">Select 1 or more...</div>
</td>
<td class="filter-case-status">
<input type="hidden" name="filterCaseStatus" id="filterCaseStatus" class="input-small" value="144,733,734,150,152,151,146,145,148,444,443">
<div class="btn-group">
<button type="button" class="btn dropdown-toggle input-large text-left filter-case-status" id="filterButtonStatus">
<span class="pull-right caret"></span>
<span id="filterCaseStatusLabel">
11 Selected
</span>
</button>
</div>
</td>
<td><i class="icon icon-user"></i> <strong>Party Name</strong><div class="muted text-small">Enter full/partial name</div></td>
<td><input type="text" name="filterPartyName" id="filterPartyName" value=""></td>
</tr>
<tr>
<td><i class="icon icon-th-list"></i> <strong>Case Number</strong></td>
<td><input type="text" name="filterCaseNumber" id="filterCaseNumber" value=""></td>
<td><i class="icon icon-th-list"></i> <strong>Parcel Number</strong></td>
<td><input type="text" name="filterParcelNumber" id="filterParcelNumber" value=""></td>
</tr>
<tr>
<td><i class="icon icon-th-list"></i> <strong>Application Number</strong></td>
<td><input type="text" name="filterAppNumber" id="filterAppNumber" value=""></td>
<td><i class="icon icon-th-list"></i> <strong>Certificate Number</strong></td>
<td><input type="text" name="filterCertNumber" id="filterCertNumber" value=""></td> 
</tr>
<tr>
<td><i class="icon icon-th-list"></i> <strong>Property Address</strong></td>
<td><input type="text" name="filterPropAddress" id="filterPropAddress" value=""></td>
<td><i class="icon icon-calendar"></i> <strong>Sale Date</strong><div class="muted text-small">Date Range</div></td>
<td class="text-small">
<div class="pull-right">
To <br><input type="text" class="calendar-picker input-small hasDatepicker" name="filterSaleDateStop" id="filterSaleDateStop" value="02/10/2026" data-validate="Sale Date (To)">
<div class="text-center text-required hide" id="saleDateTo"><i class="icon icon-info-sign"></i> invalid date!</div>
</div>
From <br><input type="text" class="calendar-picker input-small hasDatepicker" name="filterSaleDateStart" id="filterSaleDateStart" value="02/10/2026" data-validate="Sale Date (From)">
<div class="text-center text-required hide" id="saleDateFrom"><i class="icon icon-info-sign"></i> invalid date!</div>
<div class="text-center muted">Date Format: mm/dd/yyyy</div>
</td>
</tr> 
<tr>
<td>
<div><strong>Balance Type</strong></div>
</td>
<td>
<select name="filterBalanceType" id="filterBalanceType" class="selectpicker show-tick text-left" data-container="body" style="display: none;">
<option value="">Select Balance Type...</option>
<option value="surplus">Surplus Balance</option>
<option value="surplusWithoutClaim">Surplus Without Claim</option>
<option value="surplusWithoutPendingClaim" selected="selected">Surplus Without Pending Claim</option>
<option value="surplusWithClaim">Surplus With Claim</option>
</select><div class="btn-group bootstrap-select show-tick text-left"><button type="button" class="btn btn-default dropdown-toggle" data-toggle="dropdown" data-id="filterBalanceType"><div class="filter-option pull-left">Surplus Without Pending Claim</div>&nbsp;<div class="caret"></div></button><div class="dropdown-menu open"><ul class="dropdown-menu inner" role="menu"><li rel="0"><a tabindex="0" class="" style=""><span class="text">Select Balance Type...</span><i class="icon-ok check-mark"></i></a></li><li rel="1"><a tabindex="0" class="" style=""><span class="text">Surplus Balance</span><i class="icon-ok check-mark"></i></a></li><li rel="2"><a tabindex="0" class="" style=""><span class="text">Surplus Without Claim</span><i class="icon-ok check-mark"></i></a></li><li rel="3" class="selected"><a tabindex="0" class="" style=""><span class="text">Surplus Without Pending Claim</span><i class="icon-ok check-mark"></i></a></li><li rel="4"><a tabindex="0" class="" style=""><span class="text">Surplus With Claim</span><i class="icon-ok check-mark"></i></a></li></ul></div></div>
</td>
<td colspan="2"></td>
</tr> 
<tr>
<td colspan="4" class="text-center">
<a href="javascript:void(0)" class="filters-reset">Reset Filters</a>
<button type="button" class="btn btn-success filters-submit"><i class="icon-white icon-search"></i> Search</button>
</td>
</tr>
</tbody></table>
</div>
</form>
</div>
</div>
</div>
<div class="table-div box-shadow row-spacer">
<div class="header-bar">
<div class="pull-right">
<button class="btn btn-inverse load-cases" disabled="" id="batchActions"><i class="icon-white icon-folder-open"></i> Open Selected Cases</button>
</div>
Cases List
<span style="font-weight:normal;">
» 30 Cases
<span id="selectedCount" class="muted"></span>
</span>
</div>
<div class="pagination-bar">
<div class="text-right">
<div class="pull-left muted">
<select name="resultsperpage" id="resultsPerPage" class="selectpicker showtick text-left" data-width="150">
<option value="10">10 results/page</option>
<option value="20" selected="selected">20 results/page</option>
<option value="40">40 results/page</option>
<option value="50">50 results/page</option>
<option value="80">80 results/page</option>
<option value="100">100 results/page</option>
</select>
Page <strong>1</strong>/<strong>2</strong>
| Results <strong>1</strong>-<strong>20</strong>
</div>
<span class="btn-group">
<button type="button" class="btn disabled" data-page="0"><i class="icon icon-chevron-left"></i></button>
<button type="button" class="btn active" data-page="1">1</button>
<button type="button" class="btn" data-page="2">2</button>
<button type="button" class="btn" data-page="2"><i class="icon icon-chevron-right"></i></button>
</span>
</div>
</div>
<form name="caseDetailsForm" id="caseDetailsForm" method="post" action="public/cases/details">
<input type="hidden" name="caseID" id="caseID" value="">
<input type="hidden" name="openCaseList" id="openCaseList" value="">
<input type="hidden" name="isPublic" id="isPublic" value="1">
</form>
<table class="table" id="county-setup">
<thead>
<tr><td class="text-center case-check-all"><span class="label" id="caseLabel#caseID#"><i class="icon-white icon-ok"></i></span></td>
<td class="text-left">Status</td>
<td class="text-right">Case Number</td>
<td class="text-right">Date Created</td>
<td class="text-right">Application Number</td>
<td class="text-right">Parcel Number</td>
<td class="text-right">Sale Date</td>
<td class="text-right">Surplus Balance</td>
</tr></thead>
<tbody><tr class="load-case table-row link" data-caseid="84719">
<td class="case-check text-center" data-caseid="84719">
<input type="checkbox" name="selectedCases" id="case84719" value="84719|2025001673" data-caseid="84719">
<span class="label" id="caseLabel84719"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025001673</td>
<td class="text-right">10/07/2025</td>
<td class="text-right">2025001673</td>
<td class="text-right">21-43-25-01-0000B.0190</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$3,981.21</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85186">
<td class="case-check text-center" data-caseid="85186">
<input type="checkbox" name="selectedCases" id="case85186" value="85186|2025002031" data-caseid="85186">
<span class="label" id="caseLabel85186"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002031</td>
<td class="text-right">10/28/2025</td>
<td class="text-right">2025002031</td>
<td class="text-right">17-44-27-01-00003.012D</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$3.10</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85408">
<td class="case-check text-center" data-caseid="85408">
<input type="checkbox" name="selectedCases" id="case85408" value="85408|2025002093" data-caseid="85408">
<span class="label" id="caseLabel85408"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002093</td>
<td class="text-right">11/04/2025</td>
<td class="text-right">2025002093</td>
<td class="text-right">15-46-25-10-00112.0140</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$5,162.65</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85728">
<td class="case-check text-center" data-caseid="85728">
<input type="checkbox" name="selectedCases" id="case85728" value="85728|2025002143" data-caseid="85728">
<span class="label" id="caseLabel85728"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002143</td>
<td class="text-right">12/02/2025</td>
<td class="text-right">2025002143</td>
<td class="text-right">11-44-26-08-00067.0090</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$7,892.30</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85729">
<td class="case-check text-center" data-caseid="85729">
<input type="checkbox" name="selectedCases" id="case85729" value="85729|2025002144" data-caseid="85729">
<span class="label" id="caseLabel85729"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002144</td>
<td class="text-right">12/02/2025</td>
<td class="text-right">2025002144</td>
<td class="text-right">12-44-27-09-00035.001A</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$9,973.47</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85730">
<td class="case-check text-center" data-caseid="85730">
<input type="checkbox" name="selectedCases" id="case85730" value="85730|2025002145" data-caseid="85730">
<span class="label" id="caseLabel85730"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002145</td>
<td class="text-right">12/02/2025</td>
<td class="text-right">2025002145</td>
<td class="text-right">13-44-27-05-00017.013B</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$8,687.00</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85736">
<td class="case-check text-center" data-caseid="85736">
<input type="checkbox" name="selectedCases" id="case85736" value="85736|2025002151" data-caseid="85736">
<span class="label" id="caseLabel85736"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002151</td>
<td class="text-right">12/02/2025</td>
<td class="text-right">2025002151</td>
<td class="text-right">27-45-27-12-00059.0160</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$10,563.27</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85737">
<td class="case-check text-center" data-caseid="85737">
<input type="checkbox" name="selectedCases" id="case85737" value="85737|2025002152" data-caseid="85737">
<span class="label" id="caseLabel85737"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002152</td>
<td class="text-right">12/02/2025</td>
<td class="text-right">2025002152</td>
<td class="text-right">27-45-27-14-00072.0070</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$47,802.34</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85738">
<td class="case-check text-center" data-caseid="85738">
<input type="checkbox" name="selectedCases" id="case85738" value="85738|2025002153" data-caseid="85738">
<span class="label" id="caseLabel85738"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002153</td>
<td class="text-right">12/02/2025</td>
<td class="text-right">2025002153</td>
<td class="text-right">01-44-26-01-00011.0120</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$9,542.00</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85739">
<td class="case-check text-center" data-caseid="85739">
<input type="checkbox" name="selectedCases" id="case85739" value="85739|2025002154" data-caseid="85739">
<span class="label" id="caseLabel85739"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002154</td>
<td class="text-right">12/02/2025</td>
<td class="text-right">2025002154</td>
<td class="text-right">27-45-27-14-00072.0080</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$51,830.20</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85749">
<td class="case-check text-center" data-caseid="85749">
<input type="checkbox" name="selectedCases" id="case85749" value="85749|2025002173" data-caseid="85749">
<span class="label" id="caseLabel85749"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002173</td>
<td class="text-right">12/02/2025</td>
<td class="text-right">2025002173</td>
<td class="text-right">12-45-26-09-00098.0120</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$32,053.72</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85753">
<td class="case-check text-center" data-caseid="85753">
<input type="checkbox" name="selectedCases" id="case85753" value="85753|2025002179" data-caseid="85753">
<span class="label" id="caseLabel85753"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002179</td>
<td class="text-right">12/02/2025</td>
<td class="text-right">2025002179</td>
<td class="text-right">32-43-23-C2-04118.0030</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$20,797.85</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85755">
<td class="case-check text-center" data-caseid="85755">
<input type="checkbox" name="selectedCases" id="case85755" value="85755|2025002183" data-caseid="85755">
<span class="label" id="caseLabel85755"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002183</td>
<td class="text-right">12/02/2025</td>
<td class="text-right">2025002183</td>
<td class="text-right">36-43-27-01-00006.0050</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$6,672.84</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85863">
<td class="case-check text-center" data-caseid="85863">
<input type="checkbox" name="selectedCases" id="case85863" value="85863|2025001679" data-caseid="85863">
<span class="label" id="caseLabel85863"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025001679</td>
<td class="text-right">12/09/2025</td>
<td class="text-right">2025001679</td>
<td class="text-right">01-44-23-C3-02053.0440</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$18,419.48</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85865">
<td class="case-check text-center" data-caseid="85865">
<input type="checkbox" name="selectedCases" id="case85865" value="85865|2025002139" data-caseid="85865">
<span class="label" id="caseLabel85865"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002139</td>
<td class="text-right">12/09/2025</td>
<td class="text-right">2025002139</td>
<td class="text-right">13-44-27-L1-05018.001B</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$7,485.43</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85867">
<td class="case-check text-center" data-caseid="85867">
<input type="checkbox" name="selectedCases" id="case85867" value="85867|2025002164" data-caseid="85867">
<span class="label" id="caseLabel85867"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002164</td>
<td class="text-right">12/09/2025</td>
<td class="text-right">2025002164</td>
<td class="text-right">36-44-26-05-00032.0190</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$21,154.26</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85868">
<td class="case-check text-center" data-caseid="85868">
<input type="checkbox" name="selectedCases" id="case85868" value="85868|2025002178" data-caseid="85868">
<span class="label" id="caseLabel85868"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002178</td>
<td class="text-right">12/09/2025</td>
<td class="text-right">2025002178</td>
<td class="text-right">25-43-23-C1-02327.B130</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$20,641.10</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85869">
<td class="case-check text-center" data-caseid="85869">
<input type="checkbox" name="selectedCases" id="case85869" value="85869|2025002184" data-caseid="85869">
<span class="label" id="caseLabel85869"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002184</td>
<td class="text-right">12/09/2025</td>
<td class="text-right">2025002184</td>
<td class="text-right">36-44-26-L4-08082.0200</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$17,757.57</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85875">
<td class="case-check text-center" data-caseid="85875">
<input type="checkbox" name="selectedCases" id="case85875" value="85875|2025002197" data-caseid="85875">
<span class="label" id="caseLabel85875"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002197</td>
<td class="text-right">12/09/2025</td>
<td class="text-right">2025002197</td>
<td class="text-right">23-44-27-01-00002.012B</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$9,158.87</td>
</tr> 
<tr class="load-case table-row link" data-caseid="85882">
<td class="case-check text-center" data-caseid="85882">
<input type="checkbox" name="selectedCases" id="case85882" value="85882|2025002207" data-caseid="85882">
<span class="label" id="caseLabel85882"><i class="icon-white icon-ok"></i></span>
</td>
<td class="text-left">ACTIVE - SOLD BIDDER</td>
<td class="text-right">2025002207</td>
<td class="text-right">12/09/2025</td>
<td class="text-right">2025002207</td>
<td class="text-right">12-44-27-11-00041.0200</td>
<td class="text-right">02/10/2026</td>
<td class="text-right">$11,461.45</td>
</tr> 
</tbody></table>
</div>
</div></div>
<div class="site-footer public">
©Copyright 2012-2026 - Real<strong>TDM</strong> is powered by Realauction.com
<span>
<img src="includes/images/global/realtdm-logo-publicHeader.png">
REAL<strong>TDM</strong>
</span>
</div>

<script src="includes/javascript/jquery.js"></script>
<script src="includes/javascript/jquery-ui-1.10.3.custom.min.js"></script>
<script src="includes/javascript/bootstrap.min.js"></script>
<script src="includes/javascript/bootstrap-select.min.js"></script>
<script src="includes/javascript/main.js?v=1.0.68.001"></script>
<script src="includes/javascript/public/public.js?v=1.0.68.001"></script>

<div id="ui-datepicker-div" class="ui-datepicker ui-widget ui-widget-content ui-helper-clearfix ui-corner-all"></div></body>